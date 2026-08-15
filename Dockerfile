# Production Dockerfile for LFA — The UPSC Helper
FROM python:3.11-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose port (default 8000)
ENV PORT=8000
EXPOSE 8000

# Run production server
CMD ["python", "server.py"]
