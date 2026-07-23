# Description

This repository contains simple examples demonstrating how packages for multithreading, asynchronous programming, and multiprocessing work. 

These notebooks are not a book, nor do they pretend to be one. They are simply a review of topics related to the three main concurrent programming packages in Python.

# The Background

While language models today allow for a quick review of these topics, I undertook an exhaustive review because, upon receiving an interview project, I realized I needed to revisit many details things one tends to forget through disuse, specifically regarding how to apply them in the context of model deployment.

The `demo` folder contains a version of the exercise I was assigned. The goal was to build an API and perform dynamic batch inference, simulating data arrival in batches of 5000 rps.

*I am not sharing company information or the specific details of the original code they provided for generating the events.*

# Environment for running the demo and examples:

Follow the instructions below to set up the environment using `uv` and install the minimum requirements needed to run the demo and the notebooks.

## Demo: 

### uv and Docker Compose 

`uv` is used to create a local environment for working with the minimum necessary packages (`requirements.txt`). Docker Compose is used to integrate Redis and the inference component.


Follow the instructions to generate and test the code.

```bash
# 1. Create the env
uv venv curpy_env --python 3.12
# 2.active the env
source curpy_env/bin/activate

# 3. Install the necessary libraries. 
uv pip install -r requirements.txt
uv run ipython kernel install --user --name=curpy_env

```

## demo
```bash
# 4. Test the environment; check if Torch, Requests, Redis, and FastAPI are installed.
uv run demo/test_env.py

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
source curpy_env/bin/activate 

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
uv venv curpy_env --python 3.10
# 2.active the env
source curpy_env/bin/activate

# 3. Install the necessary libraries. 
uv pip install -r requeriments.txt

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
source curpy_env/bin/activate 

# 2. Execute the event generator ---> Send the data to "http://localhost:8000/ingest"
uv run  event_generator.py

```


### Stop redis

```bash
docker stop $(docker ps -q)
```
---

# Sources

Much of the information in the examples comes from various websites and queries on Google, Gemini, and Claude. My role was simply to organize the material and run some examples to review each topic and detail.

I will try to share links to all the source sites at the end.



# Links
TODO