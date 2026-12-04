
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/ ./app/
COPY run.py .

# Create a non-root user
RUN useradd --create-home appuser

# Give application directory ownership to appuser
RUN chown -R appuser:appuser /app

# Run as non-root user
USER appuser

# Expose Flask application port
EXPOSE 8000

# Start Flask application
CMD ["python", "run.py"]
