# 📡 Telecom Network Outage Prediction

An ML-powered web application that predicts the risk of telecom network outages using network performance metrics such as traffic volume, active users, packet loss, latency, CPU usage, memory usage, and error rate.

The application is built using **Python, Flask, and Scikit-learn** with a Random Forest classification model and a modular backend architecture.

---

## 🚀 Features

* 🤖 Random Forest based outage-risk prediction
* 🔗 Scikit-learn ML Pipeline
* 🌐 Flask web application
* 📊 Network risk percentage
* 📋 Prediction history
* 🔌 REST API support
* 📝 Application logging
* 🧩 Modular backend architecture
* 🎨 Responsive web interface

---

## 🛠️ Tech Stack

**Language:** Python

**Machine Learning:** Scikit-learn, Random Forest

**Backend:** Flask

**Frontend:** HTML, CSS, JavaScript

**Libraries:** Pandas, NumPy, Joblib

**Tools:** VS Code, Git, GitHub

---

## 📊 Input Features

The model uses the following network parameters:

| Feature          | Description                 |
| ---------------- | --------------------------- |
| Traffic Volume   | Network traffic volume      |
| Active Users     | Number of active users      |
| Packet Loss (%)  | Percentage of lost packets  |
| Latency (ms)     | Network communication delay |
| CPU Usage (%)    | CPU utilization             |
| Memory Usage (%) | Memory utilization          |
| Error Rate       | Network/system error rate   |

---

## 🔄 How It Works

```text
Network Metrics
      ↓
Flask Application
      ↓
Input Processing
      ↓
Scikit-learn Pipeline
      ↓
Random Forest Classifier
      ↓
Outage Risk Prediction
      ↓
Network Status + Risk %
```

The user enters the network metrics through the web interface. The Flask backend sends the input to the trained Machine Learning pipeline, which predicts the network's outage risk.

---

## 🖥️ Application

### Prediction

Users can enter network performance values and generate an outage-risk prediction.

### Result

The application displays:

* Network status
* Risk classification
* Risk percentage
* Option to make another prediction
* Option to view prediction history

### Prediction History

Previous predictions can be viewed through the history page.

---

## 📁 Project Structure

```text
TELECOMMUNICATIONS-FLASK/
│
├── app/
│   ├── static/
│   │   ├── style.css
│   │   └── telecommunication-tower-with-5g-cellular-network.jpg
│   │
│   ├── templates/
│   │   ├── history.html
│   │   ├── index.html
│   │   └── result.html
│   │
│   ├── __init__.py
│   ├── model_loader.py
│   ├── routes.py
│   └── services.py
│
├── logs/
│   └── app.log
│
├── models/
│   └── model.pkl
│
├── config.py
├── requirements.txt
├── run.py
├── train.py
└── README.md
```

---

## 🧩 Main Components

### `train.py`

Trains the Random Forest model using the available network data and saves the trained model.

### `model_loader.py`

Loads the trained Machine Learning model for use by the Flask application.

### `routes.py`

Handles Flask routes, user requests, predictions, and application navigation.

### `services.py`

Contains the core prediction and application logic separately from the Flask routes.

### `templates/`

Contains the HTML pages:

* `index.html` — prediction input page
* `result.html` — prediction result
* `history.html` — prediction history

### `static/`

Contains frontend resources such as CSS and the telecom network background image.

### `models/model.pkl`

Stores the trained Machine Learning model used for prediction.

### `logs/app.log`

Stores application logs for monitoring and debugging.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/telecom-network-outage-prediction.git
```

```bash
cd telecom-network-outage-prediction
```

### 2. Create a Virtual Environment

**Windows**

```bash
python -m venv venv
```

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Train the Model

```bash
python train.py
```

This generates the trained model used by the application.

### Start the Flask Application

```bash
python run.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

## 📈 Example

### Input

```text
Traffic Volume : 850
Active Users   : 420
Packet Loss    : 2.5%
Latency        : 80 ms
CPU Usage      : 72%
Memory Usage   : 68%
Error Rate     : 1.8%
```

### Output

```text
Network Status : Low Risk
Risk           : 9.5%
```

The prediction depends on the values provided and the trained Machine Learning model.

---

## 🧠 Machine Learning Model

The project uses a **Random Forest Classifier** to classify network conditions based on the provided network metrics.

A Scikit-learn Pipeline is used to keep the model processing and prediction workflow consistent between training and application inference.

---

## 🔮 Future Improvements

* Real-time network monitoring
* Live telecom network data integration
* Advanced anomaly detection
* Time-series outage prediction
* Database integration
* User authentication
* Docker deployment
* Cloud deployment
* Automated model retraining
* Network outage alerts

---

## 🎯 Objective

The objective of this project is to demonstrate how Machine Learning can be integrated with a Flask web application to analyze network performance and provide early indications of potential telecom network outages.

---

## 👨‍💻 Author

**Tejaswini Yandapalli**

Computer Science Engineering — Data Science

[GitHub](https://github.com/YandapalliTejaswini) 

---

⭐ If you find this project useful, consider giving the repository a star.
