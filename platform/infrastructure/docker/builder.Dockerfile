FROM python:3.12-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy the builder source code
COPY development/backend/microservices/builder/ /app/

# Create requirements.txt if it doesn't exist
RUN echo "fastapi==0.109.0" > /tmp/requirements.txt && \
    echo "uvicorn[standard]==0.27.0" >> /tmp/requirements.txt && \
    echo "pydantic==2.5.3" >> /tmp/requirements.txt && \
    echo "pydantic-settings==2.1.0" >> /tmp/requirements.txt && \
    echo "jinja2==3.1.3" >> /tmp/requirements.txt && \
    echo "pyyaml==6.0.1" >> /tmp/requirements.txt && \
    echo "python-multipart==0.0.6" >> /tmp/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Set Python path
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=40s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

# Run the application
CMD ["python", "-m", "uvicorn", "core.python.host.startup.main:app", "--host", "0.0.0.0", "--port", "8000"]