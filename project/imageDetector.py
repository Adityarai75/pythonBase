import tensorflow as tf
from keras.api.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from keras.api.preprocessing import image
import numpy as np

# Load the pre-trained MobileNetV2 model
model = MobileNetV2(weights="imagenet")

def classify_image(img_path):
    # Load image and preprocess
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)

    # Predict the image class
    predictions = model.predict(img_array)
    decoded_predictions = decode_predictions(predictions, top=3)[0]  # Top 3 predictions

    # Print predictions
    for i, (imagenet_id, label, score) in enumerate(decoded_predictions):
        print(f"{i+1}: {label} ({score*100:.2f}%)")

# Example usage
image_path = "r.jpg"  # Replace with the path of your image
classify_image(image_path)