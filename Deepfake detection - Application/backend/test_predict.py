import os
import tensorflow as tf
import numpy as np
from PIL import Image
import sys

# Suppress warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

print("Starting prediction test...")

try:
    # 1. Load Model
    model_path = "best_deepfake_model_fixed.keras"
    if not os.path.exists(model_path):
        print(f"Error: Model file {model_path} not found.")
        sys.exit(1)
        
    print(f"Loading model from {model_path}...")
    model = tf.keras.models.load_model(model_path)
    print("Model loaded.")

    # 2. Create Dummy Image
    print("Creating dummy image...")
    # Create a white image
    image = Image.new('RGB', (100, 100), color = 'white')
    
    # 3. Preprocess (Logic from inference.py)
    print("Preprocessing image...")
    image = image.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_array = (img_array - 127.5) / 127.5
    img_array = np.expand_dims(img_array, axis=0)
    
    print(f"Input shape: {img_array.shape}")
    
    # 4. Predict
    print("Running prediction...")
    prediction = model.predict(img_array)
    print(f"Raw prediction output: {prediction}")
    
    confidence = float(prediction[0][0])
    print(f"Confidence: {confidence}")
    
    print("Prediction test PASSED.")

except Exception as e:
    print(f"\nFATAL ERROR during prediction test:")
    print(e)
    import traceback
    traceback.print_exc()
    sys.exit(1)
