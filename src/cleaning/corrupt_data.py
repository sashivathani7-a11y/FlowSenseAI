import pandas as pd
import numpy as np
import random

# Load Dataset
df = pd.read_csv("data/synthetic/traffic_data.csv")

print(df.head())

print("\nRows:", len(df))

# ==========================
# Introduce Missing Values
# ==========================

def introduce_missing_values(df):

    columns = [
        "Weather",
        "Vehicle_Count",
        "Average_Speed",
        "Signal_Delay",
        "Accident"
    ]

    for column in columns:

        # Make about 5% of values missing
        missing_index = df.sample(frac=0.05).index

        df.loc[missing_index, column] = np.nan

    return df

# ==========================
# Introduce Duplicate Records
# ==========================

def introduce_duplicates(df):

    # Select 2% of rows
    duplicate_rows = df.sample(frac=0.02)

    # Append them back
    df = pd.concat([df, duplicate_rows], ignore_index=True)

    return df

def introduce_invalid_values(df):

    invalid_rows = df.sample(frac=0.03).index

    weather_options = ["Sunnyyyyy", "Stormmmmm", "ABC", "Unknown"]

    for idx in invalid_rows:

        choice = random.randint(1, 4)

        if choice == 1:
            df.loc[idx, "Vehicle_Count"] = -10

        elif choice == 2:
            df.loc[idx, "Average_Speed"] = 180

        elif choice == 3:
            df.loc[idx, "Weather"] = random.choice(weather_options)

        else:
            df.loc[idx, "Road_ID"] = "R999"

    return df

df = introduce_missing_values(df)
df = introduce_duplicates(df)
df = introduce_invalid_values(df)

print("\nMissing Values:\n")
print(df.isnull().sum())
print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nInvalid Vehicle Count:")
print((df["Vehicle_Count"] < 0).sum())
print("\nInvalid Speed:")
print((df["Average_Speed"] > 120).sum())
print("\nInvalid Road IDs:")
print((df["Road_ID"] == "R999").sum())


df.to_csv(
    "data/raw/traffic_data_corrupted.csv",
    index=False
)

print("\nCorrupted dataset saved successfully!")