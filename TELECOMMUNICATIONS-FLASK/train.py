import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

# Generate Synthetic Telecom Data
np.random.seed(42)
n = 5000

data = pd.DataFrame({
    "traffic_volume": np.random.normal(500, 100, n),
    "active_users": np.random.normal(1000, 200, n),
    "packet_loss": np.random.uniform(0, 5, n),
    "latency": np.random.normal(50, 10, n),
    "cpu_usage": np.random.uniform(40, 95, n),
    "memory_usage": np.random.uniform(30, 90, n),
    "error_rate": np.random.uniform(0, 10, n)
})

data["outage"] = np.where(
    (data["packet_loss"] > 3) &
    (data["latency"] > 60) &
    (data["cpu_usage"] > 85),
    1, 0
)

X = data.drop("outage", axis=1)
y = data["outage"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ML Pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", RandomForestClassifier(n_estimators=200, random_state=42))
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred))

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(pipeline, "models/model.pkl")

print("✅ Model saved successfully!")