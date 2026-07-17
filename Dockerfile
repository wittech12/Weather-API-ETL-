FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Prevent Python from writing pyc files and enable unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install dependencies first to leverage Docker cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the modular ETL pipeline files
COPY . .

# Run as non-root user for security
RUN useradd -m etluser && chown -R etluser:etluser /app
USER etluser

# Execute the main pipeline orchestrator
CMD ["python", "src/main.py"]