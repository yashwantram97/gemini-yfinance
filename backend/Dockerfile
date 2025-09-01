FROM python:3.11-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
# First try to use lockfile if it exists, otherwise create one
COPY uv.lock* ./
RUN if [ -f "uv.lock" ]; then \
        echo "Using existing uv.lock file" && \
        uv sync --frozen; \
    else \
        echo "No uv.lock found, creating dependencies" && \
        uv sync; \
    fi

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD [".venv/bin/python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
