FROM python:3.12-slim 

# Install build tools
RUN apt-get update && apt-get install -y --no-install-recommends \
        gcc \
        g++ \
    && rm -rf /var/lib/apt/lists/*

#Installation and Configuration of Python
RUN apt-get update && apt-get -y install curl git python3 python3-pip
RUN pip install --upgrade pip
RUN apt install build-essential

COPY requirements_cpu.txt .

RUN pip install --no-cache-dir -r requirements_cpu.txt

#App directory
WORKDIR /app

# Copy application source
COPY app/ ./app/

# Non-root user for security
RUN useradd --create-home appuser
USER appuser

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    REDIS_URL=redis://redis:6379 \
    MAX_INFERENCE_WORKERS=8

EXPOSE 8000


CMD ["uvicorn", "app.main:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "1", \
     "--loop", "uvloop", \
     "--http", "httptools"]
