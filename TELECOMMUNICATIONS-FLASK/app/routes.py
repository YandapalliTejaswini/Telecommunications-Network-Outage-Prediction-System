from flask import Blueprint, render_template, request
import numpy as np
from .model_loader import model

main = Blueprint('main', __name__)

# Store prediction history
history = []

# Home Page
@main.route("/")
def home():
    return render_template("index.html")


# Prediction Route
@main.route("/predict", methods=["POST"])
def predict():

    # Get input values from form
    traffic = float(request.form["traffic"])
    users = float(request.form["users"])
    packet_loss = float(request.form["packet_loss"])
    latency = float(request.form["latency"])
    cpu = float(request.form["cpu"])
    memory = float(request.form["memory"])
    error = float(request.form["error"])

    # Convert input into numpy array
    data = np.array([[traffic, users, packet_loss, latency, cpu, memory, error]])

    # Model prediction
    prediction = model.predict(data)[0]

    # Probability of outage
    probability = model.predict_proba(data)[0][1] * 100
    risk = round(probability, 2)

    # Result message
    if prediction == 1:
        message = "⚠ Network Outage Risk Detected"
        color = "red"
        status = "High Risk"
    else:
        message = "✅ Network Operating Normally"
        color = "green"
        status = "Low Risk"

    # Save to history
    history.append({
        "risk": risk,
        "status": status
    })

    # Send result to result.html
    return render_template(
        "result.html",
        risk=risk,
        message=message,
        color=color
    )


# History Page
@main.route("/history")
def show_history():
    return render_template("history.html", history=history)