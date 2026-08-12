from flask import Flask, render_template, request
import os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load Model
model = load_model("waste_classification_cnn.h5")

# Change these according to your dataset
classes = [
    "Cardboard",
    "Glass",
    "Plastic"
]


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    if 'file' not in request.files:
        return render_template("index.html", prediction="No file selected.")

    file = request.files['file']

    if file.filename == '':
        return render_template("index.html", prediction="Choose an image.")

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    img = image.load_img(filepath, target_size=(224,224))
    img = image.img_to_array(img)
    img = np.expand_dims(img, axis=0)
    img = img / 255.0

    prediction = model.predict(img)

    predicted_class = classes[np.argmax(prediction)]
    confidence = np.max(prediction) * 100

    return render_template(
        "index.html",
        prediction=predicted_class,
        confidence=f"{confidence:.2f}%"
    )


if __name__ == "__main__":
    app.run(debug=True)