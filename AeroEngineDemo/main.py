import os
import tensorflow as tf
from PIL import Image
import numpy as np
import shutil

# --- 1. Configuration ---
# Input and Output folders matching your project structure
RAW_INPUT_DIR = 'parts_images'
PROCESSED_OUTPUT_DIR = 'processed_data'
MODEL_DIR = 'model'

# Paths for the AI model files
MODEL_PATH = os.path.join(MODEL_DIR, 'keras_model.h5')
LABELS_PATH = os.path.join(MODEL_DIR, 'labels.txt')
IMAGE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.webp')

# Standardization and Model Target Sizes
STANDARDIZED_SIZE = (256, 256)
MODEL_TARGET_SIZE = (224, 224)  # Teachable Machine model default input size


# --- 2. Digitization and Standardization Function ---

def standardize_images():
    """Reads images from RAW_INPUT_DIR, resizes them, and saves standardized versions to PROCESSED_OUTPUT_DIR."""
    print("--- 1. Starting Image Standardization (RAW -> PROCESSED) ---")

    if not os.path.exists(RAW_INPUT_DIR):
        print(f"❌ ERROR: Raw input directory '{RAW_INPUT_DIR}' not found!")
        return []

    # Ensure the output directory exists
    if os.path.exists(PROCESSED_OUTPUT_DIR):
        # Clear existing processed data to ensure a fresh run
        shutil.rmtree(PROCESSED_OUTPUT_DIR)
    os.makedirs(PROCESSED_OUTPUT_DIR)
    print(f"  ✅ Created/Cleaned output directory: {PROCESSED_OUTPUT_DIR}")

    standardized_files = []

    for filename in os.listdir(RAW_INPUT_DIR):
        # Only process files that are images
        if filename.lower().endswith(IMAGE_EXTENSIONS):
            input_path = os.path.join(RAW_INPUT_DIR, filename)

            try:
                img = Image.open(input_path).convert('RGB')

                # Resize to the standard size (256x256)
                resized_img = img.resize(STANDARDIZED_SIZE)

                # Output filename is prefixed with 'std_'
                output_filename = f"std_{filename.replace(' ', '_')}"
                output_path = os.path.join(PROCESSED_OUTPUT_DIR, output_filename)

                resized_img.save(output_path)

                print(f"  ✅ Processed '{filename}' -> Saved '{output_filename}'")
                standardized_files.append(output_path)

            except Exception as e:
                print(f"  ❌ ERROR processing '{filename}': {e}")

    print(f"--- Standardization Complete: {len(standardized_files)} standardized files created ---")
    return standardized_files


# --- 3. AI Model Loading and Identification Functions (Same as before) ---

def load_ai_model():
    """Loads the Keras model and the classification labels."""
    print("\n--- 2. Loading AI Model ---")
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        print(f"  ✅ Loaded AI Model from: {MODEL_PATH}")

        with open(LABELS_PATH, 'r') as f:
            # Extract only the class names
            labels = [line.strip().split(' ')[1] for line in f.readlines()]
        print(f"  ✅ Loaded {len(labels)} categories: {labels}")
        return model, labels
    except Exception as e:
        print(f"  ❌ ERROR loading model or labels. Check the '{MODEL_DIR}' folder. Error: {e}")
        return None, None


def identify_part(image_path, model, labels):
    """Simulates the visual search and identification process."""
    try:
        # Load the standardized image and resize to the model's required input size (224x224)
        img = Image.open(image_path).resize(MODEL_TARGET_SIZE)

        # Convert to NumPy array and normalize to [-1, 1] range
        image_array = np.asarray(img, dtype=np.float32)
        normalized_image_array = (image_array / 127.5) - 1
        data = np.expand_dims(normalized_image_array, axis=0)  # Add batch dimension

        # Make the prediction
        prediction = model.predict(data, verbose=0)

        # Get the highest prediction score
        index = np.argmax(prediction)
        confidence = prediction[0][index]
        predicted_class = labels[index]

        print("\n" + "=" * 50)
        print(f"--- 3. AI-Based Part Identification Demo ---")
        print(f"🔬 Querying Image: {os.path.basename(image_path)}")
        print(f"   Predicted Part Category: {predicted_class}")
        print(f"   Visual Similarity Score: {confidence:.4f}")
        print(f"(This score is used for metadata ranking and ERP linkage [cite: 34, 41])")
        print("=" * 50 + "\n")

    except Exception as e:
        print(f"❌ ERROR during part identification: {e}")


# --- Main Execution ---
if __name__ == "__main__":

    # Phase 1: Run the standardization process
    standardized_list = standardize_images()

    # Phase 2: Load the AI Model
    model, labels = load_ai_model()

    if model and labels and standardized_list:
        # Select the last standardized image found to run the identification demo
        TEST_IMAGE_PATH = standardized_list[-1]
        identify_part(TEST_IMAGE_PATH, model, labels)
    else:
        print("\nCannot run identification demo due to missing files or errors above.")