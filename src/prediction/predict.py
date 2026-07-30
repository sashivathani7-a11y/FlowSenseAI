import joblib
import pandas as pd

# Load Model
model = joblib.load("models/traffic_model.pkl")

# Load Encoders
encoders = joblib.load("models/encoders.pkl")


def predict_congestion(
    sensor,
    road,
    scenario,
    weather,
    vehicles,
    speed,
    delay,
    accident,
):

    data = pd.DataFrame({
        "Sensor_ID": [sensor],
        "Road_ID": [road],
        "Traffic_Scenario": [scenario],
        "Weather": [weather],
        "Vehicle_Count": [vehicles],
        "Average_Speed": [speed],
        "Signal_Delay": [delay],
        "Accident": [accident],
    })

    categorical_columns = [
        "Sensor_ID",
        "Road_ID",
        "Traffic_Scenario",
        "Weather",
    ]

    for col in categorical_columns:
        data[col] = encoders[col].transform(data[col])

    # Prediction
    prediction = model.predict(data)

    # Prediction probability
    probability = model.predict_proba(data)

    confidence = round(probability.max() * 100, 2)

    # Convert prediction back to text
    congestion = encoders["Congestion_Level"].inverse_transform(prediction)[0]

    return congestion, confidence