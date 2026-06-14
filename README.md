# IT Incident Risk Analytics Platform

## Overview

The IT Incident Risk Analytics Platform is a Machine Learning application that predicts whether an IT incident is likely to become critical based on operational factors such as incident category, priority level, response time, resolution time, and affected users.

The platform combines predictive analytics with an interactive dashboard to support incident prioritization and operational decision-making.

---

## Problem Statement

Organizations handle a large number of IT incidents every day. Identifying which incidents require immediate attention is critical for maintaining service availability and reducing operational disruption.

Manual incident prioritization can be time-consuming and inconsistent, especially when incident volumes are high.

This project addresses that challenge by using Machine Learning to classify incidents as Critical or Low Risk based on historical patterns.

---

## Solution

The solution uses a Random Forest classification model trained on incident data.

For a given incident, the model analyzes:

* Incident Category
* Priority Level
* Response Time
* Resolution Time
* Number of Affected Users

The model then predicts whether the incident is likely to be critical.

The prediction is presented through an interactive Streamlit dashboard along with operational analytics and business impact indicators.

---

## Features

* Critical Incident Prediction
* Incident Analytics Dashboard
* Business Impact Assessment
* Incident Severity Visualization
* Operational Decision Support

---

## Technology Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Plotly
* Joblib

---

## Project Workflow

Incident Data

↓

Data Preprocessing

↓

Model Training

↓

Risk Prediction

↓

Dashboard Visualization

↓

Decision Support

---

## Project Structure

ITIncidentPredictor/

├── app.py

├── generate_data.py

├── train_model.py

├── incident_data.csv

├── incident_model.pkl

├── category_encoder.pkl

├── priority_encoder.pkl

├── README.md

├── BUSINESS_CASE.md

└── requirements.txt

---

## How to Run

Install dependencies:

pip install -r requirements.txt

Generate dataset:

python generate_data.py

Train the model:

python train_model.py

Launch the dashboard:

streamlit run app.py

---

## Future Enhancements

* Real-world IT incident datasets
* Incident trend forecasting
* Root cause analysis
* Explainable AI integration
* Automated reporting

---

## Project Outcome

The platform demonstrates how Machine Learning can be used to support incident management by identifying potentially critical incidents and providing actionable operational insights through a dashboard interface.
