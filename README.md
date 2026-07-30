# 🚦 FlowSenseAI

## Smart Traffic Monitoring and Congestion Prediction System

FlowSenseAI is an end-to-end Machine Learning project that predicts traffic congestion using synthetic traffic sensor data. The project demonstrates the complete Machine Learning pipeline from data generation and preprocessing to model training and deployment through an interactive Streamlit dashboard.

---

## 📌 Features

- 🚗 Synthetic Traffic Data Generation
- 🧹 Data Validation and Cleaning
- ⚙️ Feature Engineering
- 🗄️ SQLite Database Integration
- 🤖 Random Forest Machine Learning Model
- 📊 Interactive Streamlit Dashboard
- 🎯 Real-Time Congestion Prediction
- 📈 Interactive Data Visualizations

---

## 🛠️ Tech Stack

- Python
- Pandas
- Scikit-learn
- Streamlit
- Plotly
- SQLite
- Joblib

---

## 📂 Project Structure

```text
FlowSenseAI
│
├── dashboard
│   └── app.py
│
├── data
│   ├── raw
│   ├── processed
│   └── synthetic
│
├── database
│   └── traffic.db
│
├── models
│   ├── traffic_model.pkl
│   └── encoders.pkl
│
├── src
│   ├── cleaning
│   ├── features
│   ├── prediction
│   ├── preprocessing
│   ├── simulator
│   ├── storage
│   ├── training
│   └── validation
│
├── dashboard
├── reports
├── tests
├── requirements.txt
└── README.md
```

---

## 🔄 Machine Learning Workflow

```text
Traffic Data Generation
          ↓
Data Validation
          ↓
Data Cleaning
          ↓
Feature Engineering
          ↓
SQLite Database
          ↓
Random Forest Model Training
          ↓
Model Serialization
          ↓
Streamlit Dashboard
          ↓
Real-Time Congestion Prediction
```

---

## 🎯 Machine Learning Model

**Algorithm:** Random Forest Classifier

**Target Variable:** Congestion Level

**Performance:** High Accuracy on the generated traffic dataset.

---

## 📊 Dashboard Features

- Traffic Filters
- KPI Cards
- Traffic Dataset Viewer
- Weather Distribution
- Traffic Scenario Distribution
- Vehicle Count vs Average Speed
- Signal Delay Analysis
- Congestion Distribution
- AI-Based Traffic Congestion Prediction

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/sashivathani7-a11y/FlowSenseAI.git
```

Go to the project folder:

```bash
cd FlowSenseAI
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run dashboard/app.py
```

---

## 🚀 Future Enhancements

- Live Traffic API Integration
- Deep Learning Models
- Traffic Heatmaps
- GPS-Based Route Recommendation
- Real-Time Sensor Integration
- Cloud Deployment

---

## 👩‍💻 Author

**Sashi Vathani T**

B.Tech Artificial Intelligence and Data Science

Easwari Engineering College

---

## ⭐ Acknowledgement

This project was developed as an end-to-end Machine Learning application to demonstrate data preprocessing, model development, visualization, and deployment using Streamlit.