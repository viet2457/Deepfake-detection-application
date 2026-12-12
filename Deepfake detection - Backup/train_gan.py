import tensorflow as tf
import numpy as np
import os
import time
from models import build_generator, build_discriminator
from data_loader import load_real_images, save_images

# Hyperparameters
LATENT_DIM = 100
BATCH_SIZE = 32
EPOCHS = 50 # Reduced for demonstration, increase for better results
LEARNING_RATE = 0.0002
BETA_1 = 0.5

def train_gan(real_images_path, output_model_path, generated_data_path):
    # 1. Load Data
    real_images = load_real_images(real_images_path)
    if len(real_images) == 0:
        print("No real images found. Please add images to 'dataset/real_images'.")
        return None

    dataset = tf.data.Dataset.from_tensor_slices(real_images).shuffle(len(real_images)).batch(BATCH_SIZE)

    # 2. Build Models
    generator = build_generator(LATENT_DIM)
    discriminator = build_discriminator()

    # 3. Optimizers and Loss
    cross_entropy = tf.keras.losses.BinaryCrossentropy(from_logits=False)
    generator_optimizer = tf.keras.optimizers.Adam(LEARNING_RATE, beta_1=BETA_1)
    discriminator_optimizer = tf.keras.optimizers.Adam(LEARNING_RATE, beta_1=BETA_1)

    # 4. Training Step
    @tf.function
    def train_step(images):
        noise = tf.random.normal([BATCH_SIZE, LATENT_DIM])

        with tf.GradientTape() as gen_tape, tf.GradientTape() as disc_tape:
            generated_images = generator(noise, training=True)

            real_output = discriminator(images, training=True)
            fake_output = discriminator(generated_images, training=True)

            # Discriminator Loss: Real=1, Fake=0 (Standard GAN convention)
            # Note: The paper classifier uses Real=0, Fake=1. We must keep this distinction clear.
            # Here we use standard GAN labels: Real=1, Fake=0 for the DISCRIMINATOR training.
            real_loss = cross_entropy(tf.ones_like(real_output), real_output)
            fake_loss = cross_entropy(tf.zeros_like(fake_output), fake_output)
            total_disc_loss = real_loss + fake_loss

            # Generator Loss: Trick discriminator into thinking Fake is Real (1)
            gen_loss = cross_entropy(tf.ones_like(fake_output), fake_output)

        gradients_of_generator = gen_tape.gradient(gen_loss, generator.trainable_variables)
        gradients_of_discriminator = disc_tape.gradient(total_disc_loss, discriminator.trainable_variables)

        generator_optimizer.apply_gradients(zip(gradients_of_generator, generator.trainable_variables))
        discriminator_optimizer.apply_gradients(zip(gradients_of_discriminator, discriminator.trainable_variables))
        
        return gen_loss, total_disc_loss

    # 5. Training Loop
    print("Starting GAN Training...")
    for epoch in range(EPOCHS):
        start = time.time()
        
        gen_loss_avg = []
        disc_loss_avg = []
        
        for image_batch in dataset:
            # Handle partial batches
            current_batch_size = image_batch.shape[0]
            if current_batch_size != BATCH_SIZE:
                continue
                
            g_loss, d_loss = train_step(image_batch)
            gen_loss_avg.append(g_loss)
            disc_loss_avg.append(d_loss)

        print(f'Epoch {epoch+1}/{EPOCHS}, Gen Loss: {np.mean(gen_loss_avg):.4f}, Disc Loss: {np.mean(disc_loss_avg):.4f}, Time: {time.time()-start:.2f}s')
        
        # Monitor Mode Collapse: Save images every 10 epochs
        if (epoch + 1) % 10 == 0:
            noise = tf.random.normal([16, LATENT_DIM])
            img = generator(noise, training=False)
            save_images(img.numpy(), "gan_progress", prefix=f"epoch_{epoch+1}")

    # 6. Save Generator
    generator.save(output_model_path)
    print(f"Generator saved to {output_model_path}")
    
    # 7. Generate Augmentation Data
    print(f"Generating synthetic images to {generated_data_path}...")
    num_to_generate = len(real_images) # Generate same amount as real data (balanced)
    
    # Generate in batches
    for i in range(0, num_to_generate, BATCH_SIZE):
        count = min(BATCH_SIZE, num_to_generate - i)
        noise = tf.random.normal([count, LATENT_DIM])
        gen_imgs = generator(noise, training=False)
        save_images(gen_imgs.numpy(), generated_data_path, prefix=f"aug_{i}")
        
    return generator

if __name__ == "__main__":
    # Default paths
    train_gan("dataset/real_images", "generator_model.h5", "dataset/fake_images")
