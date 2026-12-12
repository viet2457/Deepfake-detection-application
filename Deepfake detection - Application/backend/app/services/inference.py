import os
import time
import numpy as np
import tensorflow as tf
from PIL import Image
import cv2
import io

class DeepfakeDetector:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DeepfakeDetector, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self):
        model_path = os.getenv("MODEL_PATH", "best_deepfake_model_fixed.keras")
        print(f"Loading model from {model_path}...")
        try:
            self._model = tf.keras.models.load_model(model_path)
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
            raise e

    def preprocess_image(self, image: Image.Image):
        # Resize to (224, 224) as required by the model (verified from training notebook)
        image = image.resize((224, 224))
        img_array = tf.keras.preprocessing.image.img_to_array(image)
        
        # Normalize to [-1, 1] as seen in data_loader.py: (images - 127.5) / 127.5
        img_array = (img_array - 127.5) / 127.5
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        return img_array

    def predict_image(self, image_bytes: bytes):
        start_time = time.time()
        
        try:
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            processed_image = self.preprocess_image(image)
            
            prediction = self._model.predict(processed_image)
            confidence = float(prediction[0][0])
            
            # Assuming output is sigmoid: 0=Real, 1=Fake as per models.py comments
            # models.py says: model.add(layers.Dense(1, activation='sigmoid')) # 0=Real, 1=Fake
            
            label = "deepfake" if confidence > 0.5 else "real"
            
            # Adjust confidence for display: if it's real (score < 0.5), the confidence of being REAL is 1 - score.
            # But the user asked for "confidence" in general. usually raw score or specific class probability.
            # I'll return the raw score representing "probability of being fake". 
            # Or I can return max probability. Let's return raw probability of being "deepfake" 
            # or maybe interpret it relative to the label.
            # User requirement: "confidence (xác suất từ 0–1)". Let's stick to probability of the predicted class.
            
            display_confidence = confidence if label == "deepfake" else 1.0 - confidence
            
            runtime = (time.time() - start_time) * 1000
            return {
                "label": label,
                "confidence": display_confidence,
                "runtime_ms": runtime
            }
        except Exception as e:
            print(f"Error during inference: {e}")
            raise e

    def predict_video(self, video_path: str, num_frames=32):
        start_time = time.time()
        cap = cv2.VideoCapture(video_path)
        
        predictions = []
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Logic to sample frames uniformly
        step = max(1, frame_count // num_frames)
        
        processed_count = 0
        
        try:
            for i in range(0, frame_count, step):
                cap.set(cv2.CAP_PROP_POS_FRAMES, i)
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Convert BGR to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(frame_rgb)
                
                processed_image = self.preprocess_image(pil_image)
                pred = self._model.predict(processed_image, verbose=0)
                predictions.append(pred[0][0])
                processed_count += 1
                
                if processed_count >= num_frames:
                    break
        finally:
            cap.release()
            
        if not predictions:
            raise ValueError("No frames could be extracted from video")
            
        avg_confidence = np.mean(predictions)
        label = "deepfake" if avg_confidence > 0.5 else "real"
        display_confidence = avg_confidence if label == "deepfake" else 1.0 - avg_confidence
        
        runtime = (time.time() - start_time) * 1000
        
        return {
            "label": label,
            "confidence": float(display_confidence),
            "runtime_ms": runtime,
            "processed_frames": processed_count
        }

detector = DeepfakeDetector()
