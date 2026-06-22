# =============================================================
# Dockerfile - HelloWorldAgent
#
# Builds the Python agent application. Ollama runs on the HOST
# machine (not in this container) so no GPU passthrough needed
# here. The container connects to Ollama over HTTP via the
# OLLAMA_BASE_URL environment variable.
#
# Build:  docker build -t hello-world-agent .
# Run:    docker compose up   (see docker-compose.yml)
# =============================================================

FROM python:3.12-slim

WORKDIR /app

# Install dependencies in a separate layer so Docker can cache
# this step — it only re-runs when requirements.txt changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy only the application source (not .venv, .env, etc.)
# .dockerignore controls what gets excluded from the build context.
COPY agents/ ./agents/
COPY main.py .

# The agent is an interactive CLI. Docker must be started with
# -it flags (docker-compose handles this via stdin_open + tty).
CMD ["python", "main.py"]
