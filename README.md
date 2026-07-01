# 🍽️ Restaurant Demand Forecasting using Machine Learning

## Project Overview

This project simulates an end-to-end demand forecasting solution for a restaurant chain. The objective is to predict the next day's customer demand across multiple restaurant locations and convert those forecasts into inventory recommendations to support operational decision-making.

The project covers the complete machine learning lifecycle, including SQL-based data preparation, feature engineering, model development, evaluation, operational forecasting, and business recommendations.

---

## Business Problem

Restaurant managers need accurate demand forecasts to make informed decisions regarding inventory procurement and staffing. Underestimating demand may result in stock shortages and poor customer experience, while overestimating demand increases food waste and operational costs.

This project addresses this problem by forecasting daily customer orders and translating those predictions into estimated ingredient requirements.

---

## Tools & Technologies

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Database | PostgreSQL |
| Query Language | SQL |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Visualisation | Matplotlib, Seaborn |

---

# Project Workflow

```text
Restaurant Sales Data
        │
        ▼
PostgreSQL Database
        │
        ▼
SQL Feature Engineering
        │
        ▼
Python Data Processing
        │
        ▼
Machine Learning Models
        │
        ▼
Demand Forecast
        │
        ▼
Inventory Recommendation
```

---

## Repository Structure

```text
Restaurant-Demand-Forecasting/
│
├── data/
├── notebooks/
├── scripts/
├── sql/
├── images/
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Dataset

The synthetic dataset represents daily restaurant operations across five stores.

### Features

- Store ID
- Sales Date
- Day of Week
- Weekend Flag
- Bank Holiday
- Weather Condition
- Average Temperature
- Average Rainfall
- Promotion Status
- Total Orders
- Total Items Sold
- Revenue

---

# Feature Engineering

The forecasting dataset was enhanced using several time-series features:

- Lag 1 (Previous Day Orders)
- Lag 7 (Same Day Previous Week)
- 7-Day Rolling Mean
- 7-Day Rolling Standard Deviation
- Month
- Weekend Indicator
- Weather Variables
- Calendar Features

---

# Machine Learning Models

The following regression models were evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

Performance was evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

---

# Model Comparison

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| **Linear Regression** | **6.12** | **7.87** | **0.962** |
| XGBoost | 8.35 | 12.14 | 0.910 |
| Random Forest | 8.93 | 12.30 | 0.908 |
| Decision Tree | 10.60 | 14.92 | 0.864 |

**Linear Regression achieved the best predictive performance on the synthetic dataset and was selected as the final forecasting model.**

---
# Model Evaluation

The selected Linear Regression model was evaluated using:

- Actual vs Predicted Analysis
- Residual Distribution
- Largest Prediction Error Analysis

Residual analysis showed that prediction errors were generally centred around zero, indicating balanced model performance. The largest residual highlighted the potential benefit of incorporating additional external variables such as local events and real-time weather information.

---

# Feature Importance Analysis (XGBoost)

Although Linear Regression produced the best predictive performance, XGBoost was additionally analysed to understand which operational variables most influenced restaurant demand.

The analysis identified **Lag 7 (same day previous week's demand)** as the strongest predictor, followed by calendar and weather-related variables.

## Feature Importance



![Feature Importance](images/feature_imp.png)


---

# Operational Demand Forecast

The trained forecasting model was used to generate customer demand predictions for the next operational day.

| Store | Forecast Date | Predicted Orders |
|--------|---------------|-----------------:|
| S001 | 2023-04-01 | 266 |
| S002 | 2023-04-01 | 228 |
| S003 | 2023-04-01 | 194 |
| S004 | 2023-04-01 | 220 |
| S005 | 2023-04-01 | 205 |

---

# Inventory Recommendation

Forecasted customer demand was converted into estimated ingredient requirements using average ingredient consumption per customer order.

![Forecast Output](images/forecast_inventory.png)

---

# Business Recommendations

- Use daily demand forecasts to optimise inventory procurement.
- Increase stock allocation for stores with higher forecasted demand.
- Retrain forecasting models periodically using newly collected sales data.
- Incorporate external variables such as local events, holidays and real-time weather forecasts.
- Integrate forecasting outputs with inventory management and staff scheduling systems.

---

# Future Improvements

Potential enhancements include:

- Recursive 7-day demand forecasting.
- Menu-level demand forecasting.
- Real-time weather integration.
- Automated daily model retraining.
- Streamlit dashboard for interactive forecasting.
- Cloud deployment for production use.

---

# Key Skills Demonstrated

- Time Series Feature Engineering
- SQL Data Preparation
- PostgreSQL
- Data Cleaning & Preprocessing
- Machine Learning Model Comparison
- Regression Analysis
- Feature Importance Interpretation
- Operational Forecasting
- Inventory Planning
- Business Insight Generation

---

# Author

**Elzabeth Thomas**



