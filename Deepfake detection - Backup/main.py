import os
import sys
from train_gan import train_gan
from train_cnn import train_cnn
from dummy_data_gen import create_dummy_data

def main():
    print("=== Robust GAN-Based CNN Deepfake Detection Pipeline ===")
    
    # Paths
    REAL_DATA_PATH = "dataset/real_images"
    FAKE_DATA_PATH = "dataset/fake_images"
    GENERATOR_MODEL_PATH = "generator_model.h5"
    
    # 1. Data Check
    if not os.path.exists(REAL_DATA_PATH) or len(os.listdir(REAL_DATA_PATH)) == 0:
        print(f"No data found in {REAL_DATA_PATH}.")
        choice = input("Do you want to generate dummy data for testing? (y/n): ")
        if choice.lower() == 'y':
            create_dummy_data(path=REAL_DATA_PATH)
        else:
            print("Please add images to the dataset folder and restart.")
            return

    # 2. GAN Training (Augmentation)
    print("\n--- Phase 1: GAN Training & Data Augmentation ---")
    # Check if model already exists to skip? No, let's retrain or ask.
    # For simplicity, we'll just train.
    train_gan(REAL_DATA_PATH, GENERATOR_MODEL_PATH, FAKE_DATA_PATH)
    
    # 3. CNN Training (Detection)
    print("\n--- Phase 2: CNN Classifier Training ---")
    train_cnn(REAL_DATA_PATH, FAKE_DATA_PATH)
    
    print("\n=== Pipeline Completed Successfully ===")

if __name__ == "__main__":
    main()
