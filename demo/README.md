# ML Inference Service

A FastAPI service that ingests a real-time stream of JSON events,
runs a PyTorch model  and exposes a per-user rolling 5min median score over HTTP. Scores are persisted in Redis, so history survives service restarts.

---

## Demo: 

### uv and Docker Compose 

`uv` is used to create a local environment for working with the minimum necessary packages (`requirements.txt`). Docker Compose is used to integrate Redis and the inference component.


Follow the instructions to generate and test the code.

```bash
# 1. Create the env
uv venv eightsleep_env --python 3.10
# 2.active the env
source eightsleep_env/bin/activate

# 3. Install the necessary libraries. 
uv pip install -r requirements_cpu.txt

# 4. Test the environment; check if Torch, Requests, Redis, and FastAPI are installed.
uv run test_env.py

# 5. Generate the model weights
uv run create_model.py

# 6. Build and start API + Redis
docker compose up --build -d

```
### Tests in Docker Compose

To verify that everything is working correctly, run the following from the terminal.

```bash

# 1. Send a test event
curl -s -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{"events":[{"user_id":"user-17","timestamp":1715000000,"features":[0.5,0.4,0.3]}]}' \
  | python -m json.tool
 
# 2. Query the rolling median and zscore
curl http://localhost:8000/users/user-1/median

curl http://localhost:8000/users/user-1/zscore


# 3. Check service stats
curl http://localhost:8000/stats
```
### Open another terminal

To inject the data, you need to run the event generator; the data will be sent to the API.

```bash
# 1.env
source eightsleep_env/bin/activate 

# 2. Execute the event generator ---> Send the data to "http://localhost:8000/ingest"
uv run  event_generator.py

```


### To stop the demo

You simply need to stop Docker Compose; the event generator reports the total number of events sent once it finishes.
```bash 
docker compose down
```

---

## Demo without Docker Compose

The instructions are similar, except that for this demo, the redis Docker image is used.

### uv

```bash

# 1. Create the env
uv venv eightsleep_env --python 3.10
# 2.active the env
source eightsleep_env/bin/activate

# 3. Install the necessary libraries. 
uv pip install -r requeriments_cpu.txt

# 4. Test the environment; check if Torch, Requests, Redis, and FastAPI are installed.
uv run test_env.py

# 5. Generate the model weights
uv run create_model.py

# 6. Start Redis 
docker compose up -d redis

# 6. Run the API locally
REDIS_URL=redis://localhost:6379 \
MODEL_PATH=./inefficient_model.pt \
MAX_BATCH_SIZE=128 MAX_WAIT_MS=5 BATCHER_WORKERS=4 \
uvicorn app.main:app --reload --port 8000

```
### Open another terminal

To inject the data, you need to run the event generator; the data will be sent to the API.

```bash
# 1.env
source eightsleep_env/bin/activate 

# 2. Execute the event generator ---> Send the data to "http://localhost:8000/ingest"
uv run  event_generator.py

```


### Stop redis

```bash
docker stop $(docker ps -q)
```
---
### Env

**Note: Everything was tested on a Linux machine running Pop!_OS 22.04 LTS**

