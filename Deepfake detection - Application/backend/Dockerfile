FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for OpenCV
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
COPY test_load.py .
COPY test_predict.py .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY app /app/app

# The model file is expected to be copied here by docker-compose or build context
# We declare it here but user needs to ensure file exists or is mounted
COPY best_deepfake_model_fixed.keras /app/best_deepfake_model_fixed.keras

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
