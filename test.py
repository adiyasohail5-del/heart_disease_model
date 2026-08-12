import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

model = load_model("waste_classification_cnn.h5")

classes = [
    "Cardboard",
    "Glass",
  "Plastic"
]

img = image.load_img("test.jpg", target_size=(224,224))
img = image.img_to_array(img)
img = np.expand_dims(img, axis=0)
img = img/255.0

prediction = model.predict(img)

print("Prediction :", classes[np.argmax(prediction)])
print("Confidence :", np.max(prediction)*100)