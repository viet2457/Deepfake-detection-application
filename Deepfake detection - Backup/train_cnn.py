import tensorflow as tf
import numpy as np
import os
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from models import build_cnn_classifier
from data_loader import load_real_images

# Hyperparameters
BATCH_SIZE = 32
EPOCHS = 20

def train_cnn(real_data_path, fake_data_path):
    # 1. Load Data
    print("Loading Real images...")
    real_images = load_real_images(real_data_path)
    real_labels = np.zeros(len(real_images)) # Label 0 for Real
    
    print("Loading Fake images...")
    fake_images = load_real_images(fake_data_path)
    fake_labels = np.ones(len(fake_images)) # Label 1 for Fake
    
    if len(real_images) == 0 or len(fake_images) == 0:
        print("Error: Missing data. Ensure both real and fake images exist.")
        return

    # 2. Combine Data
    X = np.concatenate([real_images, fake_images], axis=0)
    y = np.concatenate([real_labels, fake_labels], axis=0)
    
    # 3. Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Training Data: {X_train.shape}, Test Data: {X_test.shape}")
    
    # 4. Build Model
    model = build_cnn_classifier()
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
    
    model.summary()
    
    # 5. Train
    history = model.fit(X_train, y_train,
                        epochs=EPOCHS,
                        batch_size=BATCH_SIZE,
                        validation_data=(X_test, y_test))
    
    # 6. Evaluate
    loss, acc = model.evaluate(X_test, y_test)
    print(f"\nFinal Test Accuracy: {acc*100:.2f}%")
    print(f"Final Test Loss: {loss:.4f}")
    
    # 7. Plot Results
    plot_history(history)
    
    # Save Model
    model.save("cnn_classifier.h5")
    print("Model saved to cnn_classifier.h5")

def plot_history(history):
    acc = history.history['accuracy']
    val_acc = history.history['val_accuracy']
    loss = history.history['loss']
    val_loss = history.history['val_loss']
    
    epochs_range = range(len(acc))
    
    plt.figure(figsize=(8, 8))
    plt.subplot(1, 2, 1)
    plt.plot(epochs_range, acc, label='Training Accuracy')
    plt.plot(epochs_range, val_acc, label='Validation Accuracy')
    plt.legend(loc='lower right')
    plt.title('Training and Validation Accuracy')
    
    plt.subplot(1, 2, 2)
    plt.plot(epochs_range, loss, label='Training Loss')
    plt.plot(epochs_range, val_loss, label='Validation Loss')
    plt.legend(loc='upper right')
    plt.title('Training and Validation Loss')
    plt.savefig('training_results.png')
    print("Results plot saved to training_results.png")

if __name__ == "__main__":
    train_cnn("dataset/real_images", "dataset/fake_images")
