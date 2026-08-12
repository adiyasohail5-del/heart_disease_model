# Waste Classification Using CNN

A deep learning web application that classifies waste images into different categories using a Convolutional Neural Network (CNN) and Flask.

## Features

- Upload an image of waste.
- Predicts the waste category using a trained CNN model.
- Displays prediction confidence.
- Simple and responsive web interface.
- Flask-based deployment.

## Waste Categories

The model classifies images into the following classes:

- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

> **Note:** Update the class names in `app.py` if your trained model uses a different class order.

## Project Structure

```
Waste-Classification/
│
├── app.py
├── test.py
├── requirements.txt
├── README.md
├── waste_classification_cnn.h5
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── uploads/
```

## Requirements

- Python 3.10 or later
- pip

## Installation

### 1. Clone the repository

```bash
git clone <your_repository_url>
cd Waste-Classification
```

### 2. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Model

Place the trained model file in the project root.

```
waste_classification_cnn.h5
```

## Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

## Testing the Model

Place a test image in the project folder and rename it to:

```
test.jpg
```

Run:

```bash
python test.py
```

The script prints:

- Predicted Class
- Prediction Confidence

## Technologies Used

- Python
- TensorFlow / Keras
- Flask
- NumPy
- Pillow
- HTML
- CSS

## Model Input

The application resizes uploaded images before prediction.

```python
target_size = (224, 224)
```

If your CNN was trained with another image size (for example 128×128 or 150×150), update the `target_size` in both `app.py` and `test.py`.

## Deployment

This project can be deployed on platforms such as:

- Render
- Railway
- PythonAnywhere
- Heroku (with appropriate configuration)

## Future Improvements

- Drag-and-drop image upload
- Display uploaded image preview
- Top-3 prediction probabilities
- Mobile-friendly UI
- Support for additional waste categories

## Author

Developed as a CNN-based Waste Classification project using Flask and TensorFlow.

## 🚀 Flask Web Application

This Waste Classification CNN model has been deployed as a **Flask web application**.

The application provides a user-friendly web interface where users can upload an image of waste and get the predicted waste category from the trained CNN model.

### 
Run the Application Locally

1. Clone this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Start the Flask application:

```bash
python app.py
```

4. Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

### 🛠️ Technologies Used

* Python
* Flask
* TensorFlow / Keras
* Convolutional Neural Network (CNN)
* HTML
* CSS

The Flask application serves as the web interface for the trained Waste Classification CNN model.
