import threading
from collections import deque
from typing import Any, Dict
import statistics

def percentils_idx(p:float,size:int)->float:
    """Returns the index representing the position\
          of the percentile in a list of a given size."""
    if size==0:
            return None
    
    idx=min(int(size*p),size-1)
    return idx

class StatsTracker:
    """Collects and reports metrics"""

    def __init__(self, latency_window: int = 10000) -> None:
    
        self._lock = threading.Lock()
        self.total_events_ingested = 0
        self.total_ingest_requests= 0
        self.total_median_requests= 0
        
        # `windows` for the  batch latencies(ms)
        self._latencies= deque(maxlen=latency_window) #Limited to the same `latency_window`

 
    def record_ingest(self, n_events: int, latency_ms: float) -> None:
        """Record a completed ingest request"""

        with self._lock:
            self.total_events_ingested += n_events
            self.total_ingest_requests += 1
            self._latencies.append(latency_ms)

    def get_stats(self) -> Dict[str, Any]:
        """Returns a snapshot of the service statistics"""
    
        with self._lock:
            n=len(self._latencies)
            if n>2:
                lats = statistics.quantiles(self._latencies,n=100)
                #Percentiles
                p50=lats[49]
                p90=lats[89]
                p99=lats[98]
        
                return {"total_events_ingested": self.total_events_ingested,
                    "total_ingest_requests": self.total_ingest_requests,
                    "ingest_latency_p50_ms": round(p50,2),
                    "ingest_latency_p90_ms": round(p90,2),
                    "ingest_latency_p99_ms": round(p99,2)
                }
            else:
                return {"total_events_ingested": self.total_events_ingested,
                    "total_ingest_requests": self.total_ingest_requests,
                    "ingest_latency_p50_ms": None,
                    "ingest_latency_p90_ms": None,
                    "ingest_latency_p99_ms": None}

