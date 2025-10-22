import tensorflow as tf
from tensorflow import keras
import numpy as np

# --- 1. Load and Prepare the Data (Simulates your 'processed_data') ---
# We use the Fashion MNIST dataset, which contains images of clothing items (10 classes).
print("--- 1. Loading Training Data (Simulating your Standardized Parts) ---")
# Loads data that is already split into training and testing sets
(train_images, train_labels), (test_images, test_labels) = keras.datasets.fashion_mnist.load_data()

# The class names corresponding to the labels (e.g., 0=T-shirt, 9=Ankle boot)
class_names = ['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat',
               'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot']

# Normalize the data: Scales the pixel values from 0-255 to 0-1.
# This helps the neural network learn faster.
train_images = train_images / 255.0
test_images = test_images / 255.0

# Reshape the images to add a channel dimension (28x28 -> 28x28x1), required for CNN
train_images = np.expand_dims(train_images, -1)
test_images = np.expand_dims(test_images, -1)

print(f"Data Loaded. Training Images Shape: {train_images.shape}")
print(f"Number of Part Categories (Classes): {len(class_names)}")
print("-" * 60)

# --- 2. Build the CNN Model (Phase 2.2.2: Using Deep Learning CNNs) ---
print("--- 2. Building Convolutional Neural Network (CNN) Model ---")

model = keras.Sequential([
    # Convolutional Layer 1: Learns features (edges, textures)
    keras.layers.Conv2D(filters=32, kernel_size=(3, 3), activation='relu', input_shape=(28, 28, 1)),
    # Pooling Layer 1: Reduces image size, making the model faster and less prone to overfitting
    keras.layers.MaxPooling2D(pool_size=(2, 2)),

    # Convolutional Layer 2: Learns more complex features
    keras.layers.Conv2D(filters=64, kernel_size=(3, 3), activation='relu'),
    # Pooling Layer 2
    keras.layers.MaxPooling2D(pool_size=(2, 2)),

    # Flatten Layer: Converts the 2D feature map into a 1D vector for the final layers
    keras.layers.Flatten(),

    # Dense Layer 1: Standard Neural Network layer for classification logic
    keras.layers.Dense(128, activation='relu'),

    # Output Layer: 10 neurons, one for each class. 'softmax' gives probabilities (confidence scores)
    keras.layers.Dense(len(class_names), activation='softmax')
])

# Compile the model (Define optimizer and loss function)
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

model.summary()
print("-" * 60)

# --- 3. Train the Model (Simulates 8-10 weeks of Model Training) ---
print("--- 3. Training the Model (Fitting the data) ---")
# We only train for 3 epochs (cycles) to keep the demo fast.
model.fit(train_images, train_labels, epochs=3)
print("-" * 60)

# --- 4. Test and Inference (Simulates Part Recognition/Visual Search) ---
print("--- 4. Testing & Inference (Visual Search Demo) ---")

# Evaluate the model on the test data
test_loss, test_acc = model.evaluate(test_images, test_labels, verbose=0)
print(f"Model Accuracy on Test Data: {test_acc * 100:.2f}%")

# Pick a single image to simulate a user capturing an image (Phase 2.3.1)
TEST_IMAGE_INDEX = 100
img_to_predict = test_images[TEST_IMAGE_INDEX]
true_label = class_names[test_labels[TEST_IMAGE_INDEX]]

# The model requires the image to be wrapped in a list (batch dimension)
img_to_predict = np.expand_dims(img_to_predict, axis=0)

# Make the prediction (Phase 2.2.1: Recognizing and matching)
predictions = model.predict(img_to_predict, verbose=0)
# Get the class with the highest probability (highest visual similarity score)
predicted_index = np.argmax(predictions[0])
predicted_class = class_names[predicted_index]
confidence = predictions[0][predicted_index]

print("\n" + "=" * 60)
print(f"AI Search Query (User Uploads an Image)")
print(f"   True Part/Item: {true_label}")
print(f"   Predicted Part/Item: {predicted_class}")
print(f"   Confidence Score: {confidence:.4f} (Simulating visual similarity score for ERP linkage [cite: 41])")
print("=" * 60)