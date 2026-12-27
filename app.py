
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Load trained model
model = tf.keras.models.load_model("fashion_mnist_model.keras")

class_names = [
    "T-shirt/top",
    "Trouser",
    "Pullover",
    "Dress",
    "Coat",
    "Sandal",
    "Shirt",
    "Sneaker",
    "Bag",
    "Ankle boot"
]

st.title("Fashion-MNIST AI Classifier")

st.write(
    "Upload a clothing image and let the AI model "
    "predict its category."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("L")
    st.image(image, caption="Uploaded Image")

    # Prepare image for the model
    image = image.resize((28, 28))
    image_array = np.array(image) / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    if st.button("Predict"):
        predictions = model.predict(image_array)
        predicted_class = np.argmax(predictions[0])
        confidence = np.max(predictions[0]) * 100

        st.success(
            f"Prediction: {class_names[predicted_class]}"
        )

        st.write(f"Confidence: {confidence:.2f}%")

st.info(
    "Note: This model was trained on Fashion-MNIST "
    "images. Predictions on ordinary photographs may "
    "be inaccurate."
)
