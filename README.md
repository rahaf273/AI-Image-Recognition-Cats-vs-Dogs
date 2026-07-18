# AI Image Recognition – Cats vs Dogs

## Project Overview

This project is an AI-based image recognition system that classifies images into two categories: **Cats** and **Dogs**.

The image recognition model was created and trained using **Google Teachable Machine**. After training and evaluation, the model was exported in **TensorFlow / Keras** format and integrated with a Python application.

The project also includes a web interface developed using **Flask, HTML, and CSS**, allowing users to upload an image and view the predicted class and confidence score.

---

## Task Requirements

The project was developed according to the following requirements:

1. Train an image recognition model using Google Teachable Machine.
2. Use at least two classes.
3. Evaluate the trained model.
4. Export the trained model in TensorFlow / Keras format.
5. Write a Python script that loads the model.
6. Allow an input image to be provided to the Python script.
7. Predict the class of the input image.
8. Submit the Python script, exported model files, and screenshots of the output.

---

## Classes

The model was trained using two image classes:

- Cats
- Dogs

Each class contained **108 training images**.

Total number of training images:

- Cats: 108 images
- Dogs: 108 images
- Total: 216 images

---

## Dataset

A Cats vs Dogs image dataset was used to obtain images for training and testing.

A subset of the dataset was selected for training the Teachable Machine model.

The images used for testing were separate from the training samples to evaluate the model's ability to classify new images.

---

## Model Training

The model was trained using **Google Teachable Machine – Standard Image Model**.

The following steps were performed:

1. Created a new Image Project in Google Teachable Machine.
2. Selected the Standard Image Model.
3. Created two classes: `cats` and `Dogs`.
4. Uploaded 108 cat images to the Cats class.
5. Uploaded 108 dog images to the Dogs class.
6. Trained the model using Teachable Machine.
7. After training was completed, the model status displayed `Model Trained`.

---

## Model Evaluation

The trained model was evaluated using new images that were not used during training.

### Dog Test

A dog image was uploaded to the trained model.

**Result:**

- Predicted Class: Dogs
- Confidence: 100%

The model correctly classified the image as a dog.

### Cat Test

A cat image was uploaded to the trained model.

**Result:**

- Predicted Class: cats
- Confidence: 100%

The model correctly classified the image as a cat.

The evaluation results demonstrate that the trained model successfully classified both test images.

> **Note:** These confidence scores describe the two selected test images and do not represent the model's overall accuracy on a complete test dataset.

---

## Model Export

After training and testing, the model was exported using:

**TensorFlow → Keras**

The exported model contains the following files:

- `keras_model.h5`
- `labels.txt`

The `keras_model.h5` file contains the trained image recognition model.

The `labels.txt` file contains the class labels:

```text
0 cats
1 Dogs
```

---

## Python Prediction Script

The project includes a Python script named:

`predict.py`

The script performs the following operations:

1. Loads the trained Keras model.
2. Loads the class labels.
3. Accepts an image path from the user.
4. Opens and resizes the image to 224 × 224 pixels.
5. Converts the image into a NumPy array.
6. Normalizes the image.
7. Sends the image to the trained model.
8. Predicts the image class.
9. Displays the predicted class.
10. Displays the confidence percentage.

Example:

```text
Enter image path: test_images\cat.jpg

========== Prediction ==========
Predicted Class : cats
Confidence      : 100.00%
```

---

## Web Application

In addition to the required Python prediction script, a web interface was developed using:

- Python
- Flask
- HTML
- CSS

The web application allows the user to:

1. Open the application in a web browser.
2. Select an image from the computer.
3. Upload the selected image.
4. Click the prediction button.
5. View the uploaded image.
6. View the predicted class.
7. View the confidence percentage.

---

## Project Structure

```text
ImageRecognitionProject/
│
├── app.py
├── predict.py
├── keras_model.h5
├── labels.txt
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── test_images/
│   ├── cat.jpg
│   └── dog.jpg
│
└── screenshots/
    ├── 01-model-training.png
    ├── 02-dog-evaluation.png
    ├── 03-cat-evaluation.png
    ├── 04-keras-export.png
    ├── 05-python-output.png
    └── 06-web-interface.png
```

---

## Installation

This project requires **Python 3.11**.

The required Python packages are listed in the `requirements.txt` file.

---

## How to Run

> **Requirement:** Python 3.11 is required.

1. Download the project as a ZIP file and extract it.
2. Open the project folder in Visual Studio Code.
3. Open the terminal and create a virtual environment using Python 3.11:

```powershell
py -3.11 -m venv .venv311
```

4. Activate the virtual environment:

```powershell
.\.venv311\Scripts\Activate.ps1
```

5. Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

6. Run the application:

```powershell
python app.py
```

7. Open the following address in your browser:

```text
http://127.0.0.1:5000
```

You can then select a Cat or Dog image and click the prediction button. The application will display the predicted class and confidence percentage.

---

## Running the Python Prediction Script

The model can also be tested directly using the Python prediction script.

Run:

```powershell
python predict.py
```

The program will ask you to enter the path of an image.

Example:

```text
test_images\cat.jpg
```

The program will display the predicted class and confidence score.

---

## Screenshots

The `screenshots` folder contains screenshots demonstrating the main stages and results of the project:

- `01-model-training.png` – Model training using Google Teachable Machine.
- `02-dog-evaluation.png` – Dog image evaluation result.
- `03-cat-evaluation.png` – Cat image evaluation result.
- `04-keras-export.png` – Exporting the model in TensorFlow / Keras format.
- `05-python-output.png` – Python prediction script output.
- `06-web-interface.png` – Web application prediction interface.

---

## Technologies Used

- Google Teachable Machine
- TensorFlow
- Keras
- Python
- NumPy
- Pillow
- Flask
- HTML
- CSS
- Visual Studio Code
- GitHub

---

## Conclusion

In this project, an image recognition model was successfully trained using **Google Teachable Machine** to classify images as Cats or Dogs.

The model was evaluated using new test images and successfully classified the selected cat and dog samples.

The trained model was exported in **TensorFlow / Keras** format and integrated into a Python prediction script.

A Flask-based web interface was also developed as an additional feature, allowing users to upload images and view classification results and confidence scores through a user-friendly interface.