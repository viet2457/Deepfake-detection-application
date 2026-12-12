import os
import sys

# Suppress TF logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
import tensorflow as tf

print("Starting model load test...", flush=True)

model_path = "/app/best_deepfake_model_fixed.keras"
if not os.path.exists(model_path):
    print(f"File not found: {model_path}", flush=True)
    sys.exit(1)

print(f"File exists. Size: {os.path.getsize(model_path)} bytes", flush=True)

try:
    model = tf.keras.models.load_model(model_path)
    print("Model loaded successfully!", flush=True)
except Exception as e:
    print("Error loading model:", flush=True)
    print(e, flush=True)
    import traceback
    traceback.print_exc()
    sys.exit(1)
