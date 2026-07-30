import pandas as pd

df = pd.read_csv("data/processed/traffic_data_cleaned.csv")

print(df.head())

df["Timestamp"] = pd.to_datetime(df["Timestamp"])

df["Hour"] = df["Timestamp"].dt.hour

print(df[["Timestamp", "Hour"]].head())


df["Day"] = df["Timestamp"].dt.day_name()

print(df[["Timestamp", "Day"]].head())

df["Weekend"] = df["Day"].isin(["Saturday", "Sunday"])

print(df[["Day", "Weekend"]].head())

df["Peak_Hour"] = (
    ((df["Hour"] >= 7) & (df["Hour"] <= 10)) |
    ((df["Hour"] >= 16) & (df["Hour"] <= 20))
)

print(df[["Hour", "Peak_Hour"]].head())


def traffic_density(vehicle_count):
    if vehicle_count < 30:
        return "Low"
    elif vehicle_count < 70:
        return "Medium"
    else:
        return "High"

df["Traffic_Density"] = df["Vehicle_Count"].apply(traffic_density)

print(df[["Vehicle_Count","Traffic_Density"]].head())

def speed_category(speed):
    if speed < 30:
        return "Slow"
    elif speed < 60:
        return "Moderate"
    else:
        return "Fast"

df["Speed_Category"] = df["Average_Speed"].apply(speed_category)

print(df[["Average_Speed","Speed_Category"]].head())

def delay_category(delay):
    if delay < 20:
        return "Low"
    elif delay < 60:
        return "Medium"
    else:
        return "High"

df["Delay_Category"] = df["Signal_Delay"].apply(delay_category)

print(df[["Signal_Delay","Delay_Category"]].head())

def congestion_score(row):

    score = 0

    # Vehicle Count
    score += min(row["Vehicle_Count"], 100) * 0.4

    # Signal Delay
    score += min(row["Signal_Delay"], 100) * 0.3

    # Speed (lower speed = higher congestion)
    score += (100 - min(row["Average_Speed"], 100)) * 0.2

    # Accident
    score += row["Accident"] * 20

    return round(min(score, 100), 2)

df["Congestion_Score"] = df.apply(congestion_score, axis=1)

def congestion_label(score):

    if score < 35:
        return "Low"

    elif score < 70:
        return "Medium"

    else:
        return "High"

df["Congestion_Label"] = df["Congestion_Score"].apply(congestion_label)

print(
    df[
        [
            "Vehicle_Count",
            "Average_Speed",
            "Signal_Delay",
            "Accident",
            "Congestion_Score",
            "Congestion_Label",
        ]
    ].head()
)