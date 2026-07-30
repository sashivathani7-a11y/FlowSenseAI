import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ==============================
# Load Dataset
# ==============================

df = pd.read_csv("data/processed/traffic_data_cleaned.csv")

print("Dataset Preview")
print(df.head())

# ==============================
# Encode Categorical Columns
# ==============================

categorical_columns = [
    "Weather",
    "Traffic_Scenario",
    "Road_ID",
    "Sensor_ID",
    "Congestion_Level"
]

encoders = {}

for col in categorical_columns:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])
    encoders[col] = encoder

print("\nEncoded Dataset")
print(df.head())

# ==============================
# Prepare Features
# ==============================

X = df.drop("Congestion_Level", axis=1)
y = df["Congestion_Level"]

print("\nShape Before Removing Timestamp")
print(X.shape)
print(y.shape)

# Remove Timestamp
X = X.drop("Timestamp", axis=1)

# ==============================
# Train Test Split
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Shape :", X_train.shape)
print("Testing Shape  :", X_test.shape)

# ==============================
# Train Model
# ==============================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ==============================
# Prediction
# ==============================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy :", accuracy)

print("\nClassification Report")
print(classification_report(y_test, predictions))

# ==============================
# Save Model
# ==============================

joblib.dump(model, "models/traffic_model.pkl")

# Save Encoders
joblib.dump(encoders, "models/encoders.pkl")

print("\nModel Saved Successfully!")
print("Encoders Saved Successfully!")

# ==============================
# Feature Importance
# ==============================

importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance")
print(importance)