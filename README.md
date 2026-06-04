
# Machine Learning for Real-Time Fuel Consumption Prediction and Driving Profile Classification using ECU Data

## Overview

This project focuses on predicting vehicle fuel consumption in real time and classifying driver behavior using Engine Control Unit (ECU) data. By applying Machine Learning techniques, the system helps analyze driving patterns and estimate fuel usage, enabling improved fuel efficiency and smarter driving decisions.

The project combines regression techniques for fuel consumption prediction and classification models for driving profile identification.


## Problem Statement

Fuel consumption is highly influenced by driving behavior and vehicle operating conditions. Traditional methods often fail to provide real-time insights into fuel efficiency and driver performance.

This project aims to:

- Predict fuel consumption using ECU sensor data.
- Classify driving behavior into different driving profiles.
- Improve vehicle efficiency through data-driven insights.
- Support eco-friendly and fuel-efficient driving practices.



## Objectives

- Analyze ECU data collected from vehicles.
- Predict fuel consumption using Machine Learning models.
- Classify driving styles based on driving patterns.
- Compare multiple Machine Learning algorithms.
- Identify the most effective model for prediction and classification.

---

## Dataset

The dataset consists of Engine Control Unit (ECU) parameters collected from vehicles.

### Features Used

- Vehicle Speed
- Engine RPM
- Throttle Position
- Fuel Rate
- Engine Load
- Acceleration
- Distance Traveled
- Fuel Consumption Indicators
- Other ECU Sensor Parameters

### Target Variables

#### Fuel Consumption Prediction
- Fuel Consumption Rate

#### Driving Profile Classification
- Eco
- Calm
- Normal
- Sporty
- Aggressive

---

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn

---

## Machine Learning Algorithms

### Fuel Consumption Prediction

- Random Forest Regressor

### Driving Profile Classification

- Logistic Regression
- Random Forest Classifier
- AdaBoost Classifier

---

## Project Workflow

### 1. Data Collection
Collected vehicle ECU data containing engine and driving parameters.

### 2. Data Preprocessing

- Handling missing values
- Removing duplicate records
- Feature selection
- Data normalization
- Encoding categorical variables

### 3. Exploratory Data Analysis (EDA)

- Distribution Analysis
- Correlation Analysis
- Outlier Detection
- Feature Importance Analysis

### 4. Model Building

#### Regression Model
Used Random Forest Regressor to predict fuel consumption.

#### Classification Models
Built and compared:
- Logistic Regression
- Random Forest
- AdaBoost

### 5. Model Evaluation

Evaluation Metrics:

#### Regression
- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

#### Classification
- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## Results

### Fuel Consumption Prediction

- Successfully predicted vehicle fuel consumption using ECU data.
- Random Forest Regressor provided strong predictive performance.

### Driving Profile Classification

The system classifies drivers into:

| Driving Profile | Description |
|---------------|-------------|
| Eco | Fuel-efficient driving style |
| Calm | Smooth and controlled driving |
| Normal | Average driving behavior |
| Sporty | High-speed and dynamic driving |
| Aggressive | Rapid acceleration and harsh driving |

Random Forest and AdaBoost achieved strong classification performance in identifying driving behavior patterns.

---

## Key Insights

- Driving behavior significantly impacts fuel consumption.
- Aggressive driving generally leads to higher fuel usage.
- Eco-driving patterns contribute to improved fuel efficiency.
- Vehicle speed and engine RPM are among the most influential features.
- Machine Learning can effectively model real-time vehicle performance.

---

## Project Structure

├── Dataset/
│   └── ECU_Data.csv
│
├── Notebooks/
│   └── Fuel_Consumption_Prediction.ipynb
│
├── Models/
│   └── Saved_Models
│
├── Images/
│   └── Visualizations
│
├── README.md
│
└── requirements.txt

---

## Installation

Clone the repository:

```bash
git clone https://github.com/kavyasaini92/your-repository-name.git
