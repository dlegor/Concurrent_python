import asyncio
import os
import time
from contextlib import asynccontextmanager
from typing import List
import redis.asyncio as aioredis

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .batcher import DynamicBatcher
from .model import InferenceModel
from .statsreport import StatsTracker
from .store import ScoreStore
# from tabulate import tabulate


#configuration
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
inference_model = InferenceModel()
stats_tracker = StatsTracker()
batcher = DynamicBatcher(inference_model) #a wrap for the model to execute the batches

#global 
store= None # Populated in lifespan 

# Data model
class Event(BaseModel):
    user_id: str 
    timestamp: int 
    features: List[float] = Field(..., min_length=3, max_length=3,
                                  description="Three float numbers are expected.")
class IngestRequest(BaseModel):
    events: List[Event] = Field(..., min_length=1)

class IngestResponse(BaseModel):
    accepted: int
    avg_latency:float

class MedianResponse(BaseModel):
    user_id: str
    median: float

class ZScoreResponse(BaseModel):
    user_id: str
    zscore: float


@asynccontextmanager
async def lifespan(app: FastAPI):
    global store
    # Startup 
    inference_model.load()          # load model weights
    batcher.start()                 # background batching worker!!!

    redis_client = aioredis.from_url(REDIS_URL,
                                     decode_responses=False,     #Encoding and decoding are performed in `store.py`
                                     max_connections=20)
    
    store = ScoreStore(redis_client=redis_client)
    await redis_client.ping()       #Testing Redis connection

    yield

    # Shutdown
    await batcher.stop()
    await redis_client.aclose()


# App
app = FastAPI(
    title="ML Inference Service - Assignment",
    description=(
        "Real-time event ingestion (from event_generator.py) with dynamic-batched PyTorch \
            scoring and per-user rolling 5-minute median via Redis."
    ),
    version="1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#Endpoints
@app.post(
    "/ingest",
    response_model=IngestResponse,
    status_code=202,
    summary="Ingest a batch of events and run ML inference",
)

async def ingest(request: IngestRequest) -> IngestResponse:
    """
    Accept a batch of JSON events, submit each feature vector to the
    DynamicBatcher, and persist all (user_id, timestamp, score) tuples to Redis.

    ---
    Example:
    ```jsonc
    // input
      {
        "events": [
        {
        "user_id": "user-3",
        "timestamp": 1715000000,   
        "features": [0.1, 0.5, 0.9]  }
        ]
        }

    // Response  202 Accepted
    { "accepted": 1 }
    ```
    """
    t0 = time.perf_counter()
    events = request.events

    features=[]
    for e in events:
        tmp=batcher.infer(e.features)
        features.append(tmp)

    #Pass the features list by unpacking it
    scores = list(await asyncio.gather(*features))

    # Persist all scores in Redis 
    entries =[]
    for e, s in zip(events, scores):
        entries.append((e.user_id, e.timestamp, s))

    await store.add_scores_batch(entries)

    latency_ms = (time.perf_counter() - t0) * 1000 #ms
    stats_tracker.record_ingest(len(events), latency_ms)

    return IngestResponse(accepted=len(events),avg_latency=len(events)/latency_ms)


@app.get(
    "/users/{user_id}/median",
    response_model=MedianResponse,
    summary="Get the rolling 5-minute median score for a user")

async def get_user_median(user_id: str) -> MedianResponse:
    """
    Return the median of all scores produced for `user_id` in the last 5 minutes.
    
    ---
    Example: 
    ```jsonc
    // 200 OK
    { "user_id": "user-42", "median": 0.04312891 }

    
    // 404 — no data in the current window
    { "detail": "No score data for user 'user-42' in the last 5 minutes." }
    ```

    """

    median = await store.get_median(user_id)
    if median is None:
        raise HTTPException(
            status_code=404,
            detail=f"No score data for user '{user_id}' in the last 5 minutes.")

    return MedianResponse(user_id=user_id, median=median)

@app.get(
    "/users/{user_id}/zscore",
    response_model=ZScoreResponse,
    summary="Get the rolling 5-minute  max z-score for a user")

async def get_user_zscore(user_id: str) -> ZScoreResponse:
    """
    Return the z-score of the maximum value received per user in the last 5 minutes
    
    ---
    Example: 
    ```jsonc
    // 200 OK
    { "user_id": "user-42", "zscore": 1.04312891 }

    
    // 404 — no data in the current window
    { "detail": "No score data for user 'user-42' in the last 5 minutes." }
    ```

    """

    zscore = await store.get_zscore(user_id)
    if zscore is None:
        raise HTTPException(
            status_code=404,
            detail=f"No score data for user '{user_id}' in the last 5 minutes.")

    return ZScoreResponse(user_id=user_id, zscore=zscore)


@app.get(
    "/stats",
    summary="Service statistics, latency percentiles, and batcher metrics",
)
async def get_stats() -> dict:
    """
    Return cumulative service counters, ingest latency percentiles, and
    dynamic-batcher observability data (avg/max batch size, total batches).
    ---
    Example

    ```jsonc
    {
    "total_events_ingested": 300000,
    "total_ingest_requests": 30000,
    "total_median_requests": 12,
    "ingest_latency_p50_ms": 2.1,
    "ingest_latency_p95_ms": 8.4,
    "ingest_latency_p99_ms": 14.7
    }
    ```
    """
    stats = stats_tracker.get_stats()
    #
    #tabulate(stats)#For local testing only
    stats["Batch"] = batcher.get_stats()
    return stats

@app.get("/health", include_in_schema=False)
async def health() -> dict:
    """health check"""
    return {"status": "ok"}
