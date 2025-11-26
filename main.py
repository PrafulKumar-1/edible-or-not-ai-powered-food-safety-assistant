import tensorflow as tf
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split

# Define image dimensions
img_width, img_height = 128, 128

# Function to create synthetic image data
def create_synthetic_data(num_samples=100):
    images = []
    labels = []
    for i in range(num_samples):
        # Create a random image (grayscale for simplicity)
        img = np.random.randint(0, 256, size=(img_height, img_width), dtype=np.uint8)
        img = Image.fromarray(img)
        img = img.convert('RGB')  # Ensure RGB format
        img_array = np.array(img) / 255.0  # Normalize pixel values

        images.append(img_array)

        # Assign a random label (0: safe, 1: unsafe)
        labels.append(np.random.randint(0, 2))

    return np.array(images), np.array(labels)

# Generate synthetic data
images, labels = create_synthetic_data(num_samples=100)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

# Define the model
model = tf.keras.models.Sequential([
    tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(img_height, img_width, 3)),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')  # Binary classification (safe/unsafe)
])

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Train the model
model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))

# Evaluate the model
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Loss: {loss}")
print(f"Accuracy: {accuracy}")

# Example prediction (using the first test image)
example_image = np.expand_dims(X_test[0], axis=0)  # Add batch dimension
prediction = model.predict(example_image)
print(f"Prediction for the first test image: {prediction[0][0]}")