import tensorflow as tf
from tensorflow.keras import layers, models

def build_generator(latent_dim=100):
    """
    Builds the DCGAN Generator model.
    Input: Latent vector (latent_dim)
    Output: RGB Image (64, 64, 3)
    """
    model = models.Sequential(name="Generator")
    
    # Foundation for 8x8 image
    n_nodes = 128 * 8 * 8
    model.add(layers.Dense(n_nodes, input_dim=latent_dim))
    model.add(layers.LeakyReLU(alpha=0.2))
    model.add(layers.Reshape((8, 8, 128)))
    
    # Upsample to 16x16
    model.add(layers.Conv2DTranspose(128, (4,4), strides=(2,2), padding='same'))
    model.add(layers.LeakyReLU(alpha=0.2))
    
    # Upsample to 32x32
    model.add(layers.Conv2DTranspose(128, (4,4), strides=(2,2), padding='same'))
    model.add(layers.LeakyReLU(alpha=0.2))
    
    # Upsample to 64x64
    model.add(layers.Conv2DTranspose(128, (4,4), strides=(2,2), padding='same'))
    model.add(layers.LeakyReLU(alpha=0.2))
    
    # Output layer: 3 channels (RGB), Tanh activation for [-1, 1] range
    model.add(layers.Conv2D(3, (3,3), activation='tanh', padding='same'))
    
    return model

def build_discriminator(input_shape=(64, 64, 3)):
    """
    Builds the DCGAN Discriminator model.
    Input: RGB Image (64, 64, 3)
    Output: Validity score (0-1)
    """
    model = models.Sequential(name="Discriminator")
    
    # Downsample from 64x64
    model.add(layers.Conv2D(64, (3,3), strides=(2,2), padding='same', input_shape=input_shape))
    model.add(layers.LeakyReLU(alpha=0.2))
    model.add(layers.Dropout(0.4))
    
    # Downsample to 16x16
    model.add(layers.Conv2D(64, (3,3), strides=(2,2), padding='same'))
    model.add(layers.LeakyReLU(alpha=0.2))
    model.add(layers.Dropout(0.4))
    
    # Flatten and Output
    model.add(layers.Flatten())
    model.add(layers.Dense(1, activation='sigmoid'))
    
    return model

def build_cnn_classifier(input_shape=(64, 64, 3)):
    """
    Builds the specific CNN Classifier described in the paper.
    Layers:
    1. Conv2D (16 filters) + Pooling
    2. Conv2D (12 filters) + Pooling
    3. Conv2D (10 filters) + Pooling
    4. Flatten + Dense (1 neuron)
    """
    model = models.Sequential(name="CNN_Classifier")
    
    # Layer 1: 16 filters
    model.add(layers.Conv2D(16, (3, 3), padding='same', input_shape=input_shape))
    model.add(layers.Activation('relu'))
    model.add(layers.MaxPooling2D(pool_size=(2, 2)))
    
    # Layer 2: 12 filters
    model.add(layers.Conv2D(12, (3, 3), padding='same'))
    model.add(layers.Activation('relu'))
    model.add(layers.MaxPooling2D(pool_size=(2, 2)))
    
    # Layer 3: 10 filters
    model.add(layers.Conv2D(10, (3, 3), padding='same'))
    model.add(layers.Activation('relu'))
    model.add(layers.MaxPooling2D(pool_size=(2, 2)))
    
    # Layer 4: Fully Connected
    model.add(layers.Flatten())
    model.add(layers.Dense(1, activation='sigmoid')) # 0=Real, 1=Fake
    
    return model
