import numpy as np
from .model_loader import load_model

model = None  # Global variable

def predict_outage(features):
    global model

    if model is None:
        model = load_model()

    features = np.array([features])
    prediction = model.predict(features)
    return int(prediction[0])