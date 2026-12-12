import tensorflow as tf
import os
import numpy as np
from tensorflow.keras.preprocessing.image import load_img, img_to_array

def load_real_images(directory, target_size=(64, 64), max_images=None):
    """
    Loads images from a directory, resizes them, and normalizes to [-1, 1].
    """
    images = []
    if not os.path.exists(directory):
        print(f"Directory not found: {directory}")
        return np.array(images)
        
    files = os.listdir(directory)
    if max_images:
        files = files[:max_images]
        
    print(f"Loading {len(files)} images from {directory}...")
    
    for filename in files:
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            try:
                path = os.path.join(directory, filename)
                img = load_img(path, target_size=target_size)
                img_array = img_to_array(img)
                images.append(img_array)
            except Exception as e:
                print(f"Error loading {filename}: {e}")
                
    images = np.array(images)
    
    if len(images) > 0:
        # Normalize to [-1, 1]
        images = (images - 127.5) / 127.5
        
    return images

def save_images(images, directory, prefix="img"):
    """
    Saves a batch of images to a directory.
    Images are expected to be in [-1, 1] range.
    """
    if not os.path.exists(directory):
        os.makedirs(directory)
        
    # Rescale to [0, 255]
    images_rescaled = 0.5 * images + 0.5
    images_rescaled = images_rescaled * 255
    
    for i, img_array in enumerate(images_rescaled):
        img = tf.keras.preprocessing.image.array_to_img(img_array)
        img.save(os.path.join(directory, f"{prefix}_{i}.png"))
