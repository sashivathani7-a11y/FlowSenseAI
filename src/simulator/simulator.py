import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
# ==========================
# Project Constants
# ==========================

NUM_RECORDS = 10000

NUM_SENSORS = 25

NUM_ROADS = 10

# ==========================
# Sensor ID Generator
# ==========================

def generate_sensor_ids():
    return [f"S{i:03d}" for i in range(1, NUM_SENSORS + 1)]


# ==========================
# Road ID Generator
# ==========================

def generate_road_ids():
    return [f"R{i:03d}" for i in range(1, NUM_ROADS + 1)]


# ==========================
# Timestamp Generator
# ==========================

def generate_timestamp(start_date):
    random_minutes = random.randint(0, 30 * 24 * 60)
    return start_date + timedelta(minutes=random_minutes)

# ==========================
# Traffic Scenario Generator
# ==========================

def get_traffic_scenario(timestamp):

    hour = timestamp.hour

    if 7 <= hour < 10:
        return "Morning Rush"

    elif 10 <= hour < 16:
        return "Normal"

    elif 16 <= hour < 20:
        return "Evening Rush"

    elif 20 <= hour < 23:
        return "Light Traffic"

    else:
        return "Night"

# ==========================
# Weather Generator
# ==========================

def generate_weather():

    weather_conditions = [
        "Clear",
        "Cloudy",
        "Rain",
        "Fog"
    ]

    probabilities = [
        0.60,
        0.20,
        0.15,
        0.05
    ]

    return np.random.choice(
        weather_conditions,
        p=probabilities
    )

# ==========================
# Vehicle Count Generator
# ==========================

def generate_vehicle_count(scenario, weather):

    if scenario == "Morning Rush":

        if weather == "Rain":
            return random.randint(90, 120)
        return random.randint(80, 100)

    elif scenario == "Evening Rush":

        if weather == "Rain":
            return random.randint(85, 110)
        return random.randint(75, 95)

    elif scenario == "Normal":

        if weather == "Rain":
            return random.randint(50, 80)
        return random.randint(40, 70)

    elif scenario == "Light Traffic":

        return random.randint(20, 40)

    else:   # Night

        return random.randint(5, 25)

# ==========================
# Average Speed Generator
# ==========================

def generate_average_speed(scenario, weather):

    if scenario == "Morning Rush":
        if weather == "Rain":
            return random.randint(15, 30)
        return random.randint(25, 40)

    elif scenario == "Evening Rush":
        if weather == "Rain":
            return random.randint(10, 25)
        return random.randint(20, 35)

    elif scenario == "Normal":
        if weather == "Rain":
            return random.randint(35, 50)
        return random.randint(45, 60)

    elif scenario == "Light Traffic":
        return random.randint(55, 70)

    else:  # Night
        return random.randint(65, 85)

# ==========================
# Signal Delay Generator
# ==========================

def generate_signal_delay(scenario, weather):

    if scenario == "Morning Rush":
        delay = random.randint(60, 120)

    elif scenario == "Evening Rush":
        delay = random.randint(50, 100)

    elif scenario == "Normal":
        delay = random.randint(20, 50)

    elif scenario == "Light Traffic":
        delay = random.randint(10, 25)

    else:
        delay = random.randint(0, 10)

    # Rain increases waiting time
    if weather == "Rain":
        delay += random.randint(10, 20)

    return delay

# ==========================
# Accident Generator
# ==========================

def generate_accident(scenario, weather):

    probability = 0.02   # Base probability (2%)

    if scenario in ["Morning Rush", "Evening Rush"]:
        probability += 0.05

    if weather == "Rain":
        probability += 0.05

    return np.random.choice(
        [0, 1],
        p=[1 - probability, probability]
    )

# ==========================
# Congestion Calculator
# ==========================

def calculate_congestion(vehicle_count,
                         average_speed,
                         signal_delay,
                         accident):

    if accident == 1:
        return "High"

    if vehicle_count > 80:
        return "High"

    if average_speed < 30:
        return "High"

    if signal_delay > 70:
        return "High"

    if vehicle_count > 50:
        return "Medium"

    if average_speed < 45:
        return "Medium"

    if signal_delay > 40:
        return "Medium"

    return "Low"

# ==========================
# Generate One Traffic Record
# ==========================

def generate_record(start_date):

    timestamp = generate_timestamp(start_date)

    sensor_id = random.choice(generate_sensor_ids())

    road_id = random.choice(generate_road_ids())

    scenario = get_traffic_scenario(timestamp)

    weather = generate_weather()

    vehicle_count = generate_vehicle_count(scenario, weather)

    average_speed = generate_average_speed(scenario, weather)

    signal_delay = generate_signal_delay(scenario, weather)

    accident = generate_accident(scenario, weather)

    congestion = calculate_congestion(
        vehicle_count,
        average_speed,
        signal_delay,
        accident
    )

    return {
        "Timestamp": timestamp,
        "Sensor_ID": sensor_id,
        "Road_ID": road_id,
        "Traffic_Scenario": scenario,
        "Weather": weather,
        "Vehicle_Count": vehicle_count,
        "Average_Speed": average_speed,
        "Signal_Delay": signal_delay,
        "Accident": accident,
        "Congestion_Level": congestion
    }
# ==========================
# Test the Functions
# ==========================

if __name__ == "__main__":

    start = datetime(2026, 7, 1)

    records = []

    for _ in range(NUM_RECORDS):
        records.append(generate_record(start))

    df = pd.DataFrame(records)

    print(df.head())

    df.to_csv(
        "data/synthetic/traffic_data.csv",
        index=False
    )

    print("\nDataset Generated Successfully!")
    print("Rows :", len(df))

   