import pickle
import os
from sklearn.ensemble import IsolationForest
import numpy as np

MODEL_PATH = 'models/isolation_forest.pkl'

def train_and_save_model():
    # Synthetic training data: [ip_hash, hour, device_hash]
    # Normal patterns: business hours (9-17), consistent IPs
    normal_data = []
    for _ in range(800):
        ip_hash = np.random.choice([100, 101, 102, 103])  # Common IPs
        hour = np.random.randint(9, 18)  # Business hours
        device_hash = np.random.choice([1, 2])  # Common devices
        normal_data.append([ip_hash, hour, device_hash])
    
    # Anomalous patterns: odd hours, unusual IPs
    anomalous_data = []
    for _ in range(200):
        ip_hash = np.random.randint(200, 300)  # Unusual IPs
        hour = np.random.choice([0, 1, 2, 3, 23, 22])  # Odd hours
        device_hash = np.random.randint(5, 10)  # Unusual devices
        anomalous_data.append([ip_hash, hour, device_hash])
    
    X_train = np.array(normal_data + anomalous_data)
    
    model = IsolationForest(contamination=0.2, random_state=42)
    model.fit(X_train)
    
    os.makedirs('models', exist_ok=True)
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)
    
    print("Model trained and saved!")

def load_model():
    if not os.path.exists(MODEL_PATH):
        train_and_save_model()
    
    with open(MODEL_PATH, 'rb') as f:
        return pickle.load(f)

def hash_ip(ip):
    return sum([int(x) for x in ip.split('.')]) % 256

def hash_device(device):
    return len(device) % 10

def predict_anomaly(ip_address, hour, device):
    model = load_model()
    
    ip_hash = hash_ip(ip_address)
    device_hash = hash_device(device)
    
    features = np.array([[ip_hash, hour, device_hash]])
    prediction = model.predict(features)
    
    return "Normal" if prediction[0] == 1 else "Anomalous"