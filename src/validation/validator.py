import pandas as pd
df = pd.read_csv("data/raw/traffic_data_corrupted.csv")

print(df.head())
print("\n========== Missing Values ==========")

print(df.isnull().sum())
print("\n========== Duplicate Rows ==========")

print(df.duplicated().sum())
print("\n========== Invalid Vehicle Count ==========")

invalid_vehicle = df[df["Vehicle_Count"] < 0]

print(len(invalid_vehicle))

print("\n========== Invalid Speed ==========")

invalid_speed = df[df["Average_Speed"] > 120]

print(len(invalid_speed))

print("\n========== Invalid Roads ==========")

invalid_roads = df[df["Road_ID"] == "R999"]

print(len(invalid_roads))
valid_weather = [
    "Clear",
    "Cloudy",
    "Rain",
    "Fog"
]

print("\n========== Invalid Weather ==========")

invalid_weather = df[
    df["Weather"].notna() &
    ~df["Weather"].isin(valid_weather)
]

print(len(invalid_weather))

print(df["Weather"].value_counts(dropna=False))