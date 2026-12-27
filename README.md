# Fashion-MNIST AI Classifier

A simple AI-powered clothing image classification application built using Python, TensorFlow, Keras, and Streamlit.

## Project Overview

This project uses a Neural Network trained on the Fashion-MNIST dataset to classify clothing images into 10 categories.

Users can upload an image through the Streamlit web application and get a predicted clothing category with a confidence score.

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Pillow
- Streamlit
- Fashion-MNIST Dataset

## Model Performance

| Metric | Result |
|---|---:|
| Training Accuracy | 91.48% |
| Validation Accuracy | 88.25% |
| Test Accuracy | 87.5% |

## Project Structure

```text
Fashion-MNIST-AI-App/
│
├── app.py
├── fashion_mnist_model.keras
├── model_report.md
└── README.md
```

## How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
python -m pip install streamlit tensorflow numpy pillow
```

3. Run the application:

```bash
python -m streamlit run app.py
```

4. Open the local URL shown in the terminal.

## Limitations

- The model was trained on 28 × 28 grayscale images.
- It may not perform accurately on ordinary real-world photographs.
- Similar clothing categories can sometimes be confused.

## Model Report

See [model_report.md](model_report.md) for dataset details, model performance, limitations, and fairness considerations.

## Author

AI/ML Mini Project