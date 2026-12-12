import numpy as np
from PIL import Image
import os

def create_dummy_data(count=100, path="dataset/real_images"):
    if not os.path.exists(path):
        os.makedirs(path)
        
    print(f"Generating {count} dummy images in {path}...")
    for i in range(count):
        # Random noise image
        img_array = np.random.randint(0, 255, (64, 64, 3), dtype=np.uint8)
        img = Image.fromarray(img_array)
        img.save(os.path.join(path, f"dummy_{i}.jpg"))
        
if __name__ == "__main__":
    create_dummy_data()
