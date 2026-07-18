import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image

# Load the trained Teachable Machine model
model = load_model("keras_model.h5", compile=False)

# Load class labels
with open("labels.txt", "r", encoding="utf-8") as file:
    class_names = [
        line.strip().split(" ", 1)[1]
        if " " in line.strip()
        else line.strip()
        for line in file.readlines()
    ]

# Ask the user to enter the image path
image_path = input("Enter image path: ")

try:
    # Open the image and convert it to RGB
    image = Image.open(image_path).convert("RGB")

    # Resize the image to the size required by Teachable Machine
    image = image.resize((224, 224))

    # Convert the image to a NumPy array
    image_array = np.asarray(image, dtype=np.float32)

    # Normalize the image values between -1 and 1
    image_array = (image_array / 127.5) - 1

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Make prediction
    prediction = model.predict(image_array, verbose=0)

    # Get the class with the highest confidence
    index = np.argmax(prediction)

    # Get class name
    class_name = class_names[index]

    # Get confidence percentage
    confidence = float(prediction[0][index]) * 100

    # Display results
    print("\n========== Prediction ==========")
    print(f"Predicted Class : {class_name}")
    print(f"Confidence      : {confidence:.2f}%")

except FileNotFoundError:
    print("\nError: Image not found. Please check the image path.")

except Exception as e:
    print("\nError:", e)