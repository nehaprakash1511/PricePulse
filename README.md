# PricePulse — AI-Powered Dynamic Pricing Platform

## Overview

PricePulse is an AI-powered dynamic pricing demonstration platform built using Python and Machine Learning.

It explores how demand, inventory levels, competitor prices and seasonal factors can influence product pricing recommendations.

The platform provides an interactive dashboard where users can analyse products, simulate pricing conditions and download pricing reports.

## Features

- AI-based product price prediction
- Product catalogue analysis
- Demand and inventory analysis
- Interactive price simulator
- Product pricing comparisons
- Downloadable CSV reports
- Interactive Streamlit dashboard

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Random Forest Regressor | Price prediction |
| Streamlit | Web application |
| Joblib | Model storage |
| Matplotlib | Data visualization |

## Machine Learning Model

**Model:** Random Forest Regressor

**Dataset:** 20 synthetic sample products

**Prediction Target:** Demonstration target price

The model uses product information such as:

- Product category
- Base price
- Demand score
- Inventory level
- Competitor price
- Seasonality
- Units sold

## Project Structure

```text
PRICEPULSE/
│
├── app.py
├── train_model.py
├── data/
│   └── products.csv
├── price_model.joblib
├── category_encoder.joblib
├── model_features.joblib
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/nehaprakash1511/PricePulse.git
```

Navigate into the project:

```bash
cd PRICEPULSE
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Important Note

PricePulse currently uses synthetic demonstration data and a demonstration pricing formula.

It does not use live competitor data or verified real-world profit results. Its recommendations are experimental model predictions, not guaranteed optimal market prices.

## Project Goal

To demonstrate how machine learning can explore dynamic pricing decisions and help users understand the relationship between product demand, inventory, competition and pricing.

---

**PricePulse © 2026 | Intelligent Commerce**
