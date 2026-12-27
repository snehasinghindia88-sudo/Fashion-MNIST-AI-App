# Fashion-MNIST AI Model Report

## 1. Project Overview
This project uses a Neural Network to classify clothing images into 10 different categories using the Fashion-MNIST dataset.

## 2. Dataset
- Dataset: Fashion-MNIST
- Training images: 60,000
- Testing images: 10,000
- Image size: 28 × 28 pixels
- Categories: T-shirt/top, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot.

## 3. Model Architecture
The model is a Neural Network built using TensorFlow and Keras.
- Flatten layer
- Dense layer with 128 neurons and ReLU activation
- Output layer with 10 neurons and Softmax activation
- Training epochs: 10

## 4. Model Performance
- Training accuracy: 91.48%
- Validation accuracy: 88.25%
- Test accuracy: 87.5%

The model achieved 87.5% accuracy on the test dataset.

## 5. Limitations
- The model may confuse visually similar clothing categories, such as Shirt and T-shirt/top.
- It was trained on small grayscale images.
- Predictions on ordinary real-world photographs may be inaccurate.
- The model works best with images similar to the Fashion-MNIST dataset.

## 6. Fairness Considerations
The dataset contains limited types of clothing images and may not represent every clothing style, design, or cultural variation. The model should not be assumed to perform equally well on all real-world clothing images.

## 7. Conclusion
The project demonstrates how a Neural Network can classify clothing images using deep learning. The model achieved 87.5% test accuracy and was integrated into a Streamlit application for image prediction.