"""
Time-series demand forecast for pickups (stub).
"""

import pickle
import datetime as dt

def forecast_demand(history, steps=7):
    avg = sum(history) / max(len(history), 1)
    return [int(avg)] * steps

def save_model():
    model = {"type": "naive_avg", "created": dt.datetime.utcnow().isoformat()}
    with open("ml/scheduler/timeseries_model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Model saved to ml/scheduler/timeseries_model.pkl")

def load_model():
    with open("ml/scheduler/timeseries_model.pkl", "rb") as f:
        return pickle.load(f)

if __name__ == "__main__":
    save_model()
    model = load_model()
    print("Loaded model:", model)
