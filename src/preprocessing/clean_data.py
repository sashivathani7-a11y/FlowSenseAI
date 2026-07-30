import pandas as pd
import numpy as np

df = pd.read_csv("data/raw/traffic_data_corrupted.csv")

print(df.head())

print("\nDataset Shape Before Cleaning:")
print(df.shape)

print("\nRemoving Duplicate Rows...")

before = len(df)

df = df.drop_duplicates()

after = len(df)

print("Rows Before :", before)
print("Rows After  :", after)
print("Duplicates Removed :", before - after)

print("\nHandling Missing Values...")

# Fill numerical columns with median
df["Vehicle_Count"] = df["Vehicle_Count"].fillna(df["Vehicle_Count"].median())
df["Average_Speed"] = df["Average_Speed"].fillna(df["Average_Speed"].median())
df["Signal_Delay"] = df["Signal_Delay"].fillna(df["Signal_Delay"].median())
df["Accident"] = df["Accident"].fillna(df["Accident"].median())

# Fill categorical column with mode
df["Weather"] = df["Weather"].fillna(df["Weather"].mode()[0])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCleaning Invalid Weather Values...")

valid_weather = [
    "Sunny",
    "Rain",
    "Cloudy",
    "Fog",
    "Clear"
]

invalid_weather = ~df["Weather"].isin(valid_weather)

print("Invalid Weather Before :", invalid_weather.sum())

df.loc[invalid_weather, "Weather"] = "Clear"

print("Invalid Weather After :",
      (~df["Weather"].isin(valid_weather)).sum())

print("\nFixing Invalid Vehicle Count...")

invalid_vehicle = df["Vehicle_Count"] < 0

print("Invalid Vehicle Count Before :", invalid_vehicle.sum())

df.loc[invalid_vehicle, "Vehicle_Count"] = 0

print("Invalid Vehicle Count After :",
      (df["Vehicle_Count"] < 0).sum())

print("\nFixing Invalid Average Speed...")

invalid_speed = df["Average_Speed"] > 120

print("Invalid Speed Before :", invalid_speed.sum())

df.loc[invalid_speed, "Average_Speed"] = 120

print("Invalid Speed After :",
      (df["Average_Speed"] > 120).sum())

print("\nFixing Invalid Road IDs...")

valid_roads = [f"R{i:03d}" for i in range(1, 11)]

invalid_road = ~df["Road_ID"].isin(valid_roads)

print("Invalid Road IDs Before :", invalid_road.sum())

df.loc[invalid_road, "Road_ID"] = "R001"

print("Invalid Road IDs After :",
      (~df["Road_ID"].isin(valid_roads)).sum())

print("\nSaving Cleaned Dataset...")

df.to_csv(
    "data/processed/traffic_data_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")