# Use a Python base image
FROM python:3.11-slim as builder

# Set the working directory inside the container
WORKDIR /app

# Install development tools (e.g., build-essential, g++)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only the requirements file first (Layer Caching!)
COPY requirements.txt .

# Install dependencies (they get cached)
RUN pip install --no-cache-dir -r requirements.txt

# --- Final Runner Stage (Multi-stage build) ---
FROM python:3.11-slim

WORKDIR /app

# Copy ONLY the installed packages from the builder stage
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy the actual code
COPY main.py .

# Inform Docker that the app runs on port 8000
EXPOSE 8000

# Start the application!
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
