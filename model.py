from sklearn.linear_model import LinearRegression
from datetime import datetime

def extract_features(entry):
    dt = datetime.strptime(entry["time"], "%Y-%m-%d %H:%M")
    return [dt.hour, dt.weekday(), dt.day]

def train_model(history):
    X, y = [], []
    for entry in history:
        X.append(extract_features(entry))
        y.append(entry["price"])
    model = LinearRegression()
    model.fit(X, y)
    return model
