import os
import numpy as np
from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from PIL import Image
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load the trained Teachable Machine model
model = load_model("keras_model.h5", compile=False)

# Load class labels and remove the numeric index
with open("labels.txt", "r", encoding="utf-8") as file:
    class_names = [
        line.strip().split(" ", 1)[1]
        if " " in line.strip()
        else line.strip()
        for line in file.readlines()
    ]


def predict_image(image_path):
    # Open image and convert to RGB
    image = Image.open(image_path).convert("RGB")

    # Resize to Teachable Machine input size
    image = image.resize((224, 224))

    # Convert to NumPy array
    image_array = np.asarray(image, dtype=np.float32)

    # Normalize the image
    image_array = (image_array / 127.5) - 1

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Make prediction
    prediction = model.predict(image_array, verbose=0)

    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence = float(prediction[0][index]) * 100

    return class_name, confidence


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None
    image_filename = None
    error = None

    if request.method == "POST":
        if "image" not in request.files:
            error = "Please select an image."
        else:
            image = request.files["image"]

            if image.filename == "":
                error = "Please select an image."
            else:
                filename = secure_filename(image.filename)
                image_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                image.save(image_path)

                try:
                    prediction, confidence = predict_image(image_path)
                    image_filename = filename
                except Exception as e:
                    error = f"Error processing image: {str(e)}"

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        image_filename=image_filename,
        error=error
    )


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    from flask import send_from_directory
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )


if __name__ == "__main__":
    app.run(debug=True)