# Cryptocurrency Volatility Prediction

A Machine Learning project that predicts cryptocurrency volatility using historical market data. Built with Python, Scikit-learn, and deployed as a Streamlit web application.

---

## Project Overview

Cryptocurrency markets are highly volatile. This project builds a **Random Forest Regression model** to predict future volatility levels based on historical OHLC (Open, High, Low, Close) prices, trading volume, and market capitalization data.

**Model Performance:**
-  R² Score: **0.85** (model explains 85% of volatility)
-  MAE: **1.54%** (average prediction error)
-  Dataset: **71,379 records** across **55 cryptocurrencies** (2013–2022)

---

##  Live Demo

![Streamlit App](screenshots/app_screenshot.png)

Run locally:
```bash
streamlit run app.py
```
Then open: `http://localhost:8501`

---

##  Project Structure

```
Crypto-Volatility-Prediction/
│
├──  analysis.ipynb                  # Main Jupyter notebook (full pipeline)
├──  app.py                     # Streamlit web application
├──  requirements.txt           # Python dependencies
│
├── data/
│   ├── dataset.csv               # Original raw dataset
│   ├── crypto_cleaned.csv        # Cleaned dataset
│   └── crypto_features.csv      # Feature engineered dataset
│
├── models/
│   ├── crypto_model.pkl          # Trained Random Forest model
│   ├── crypto_scaler.pkl         # Fitted StandardScaler
│   └── feature_names.pkl        # Feature names list
│
├── plots/
│   ├── bitcoin_price_trend.png
│   ├── bitcoin_volatility.png
│   ├── volatility_by_crypto.png
│   ├── correlation_heatmap.png
│   ├── bitcoin_returns.png
│   ├── top6_price_trends.png
│   ├── marketcap_comparison.png
│   └── model_results.png
│
└── docs/
    ├── HLD_Document.docx         # High Level Design
    ├── LLD_Document.docx         # Low Level Design
    └── Final_Report.docx         # Final project report
```

---

##  How to Run This Project

### Step 1 — Clone the Repository
```bash
git clone https://github.com/Pratiksha-Yadav618/Crypto-Volatility-Prediction.git
cd Crypto-Volatility-Prediction
```

### Step 2 — Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows

```

### Step 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the Streamlit App
```bash
streamlit run app.py
```

---

## ML Pipeline

```
Raw Data (72,946 rows)
      ↓
Data Cleaning (handle missing values, remove invalid prices)
      ↓
EDA (price trends, volatility analysis, correlation heatmap)
      ↓
Feature Engineering (moving averages, volatility, liquidity ratio)
      ↓
Model Training (Random Forest, 80/20 split, StandardScaler)
      ↓
Model Evaluation (R²=0.85, MAE=1.54%, RMSE=30.24)
      ↓
Deployment (Streamlit Web App)
```

---

## Dataset

- **Source:** [Cryptocurrency Historical Prices Dataset (PW)]
- **Records:** 71,379 rows after cleaning
- **Coins:** 55 cryptocurrencies
- **Date Range:** May 2013 – October 2022
- **Features:** date, crypto_name, open, high, low, close, volume, marketCap

---

##  Features Used for Model

| Feature | Description |
|---------|-------------|
| `open, high, low, close` | OHLC price data |
| `volume, marketCap` | Trading activity |
| `daily_return` | Daily % price change |
| `MA_7` | 7-day moving average |
| `MA_30` | 30-day moving average |
| `volatility_30d` | 30-day rolling std of returns |
| `liquidity_ratio` | volume / marketCap |
| `price_range` | high - low |

**Target Variable:** `target_volatility` (future 7-day volatility)

---

## Key Findings

- **Shiba Inu** is the most volatile cryptocurrency
- **Bitcoin** peaked at **$67,566** on November 8, 2021
- All top cryptocurrencies show **positive correlation** with each other
- **Bitcoin & Litecoin** have the strongest correlation (0.66)
- High volatility aligns with major bull runs (2017 & 2021)

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.12 | Core language |
| Pandas & NumPy | Data processing |
| Matplotlib & Seaborn | Visualizations |
| Scikit-learn | Machine learning |
| Streamlit | Web deployment |
| VS Code + Jupyter | Development environment |

---

## Documentation

| Document | Description |
|----------|-------------|
| HLD_Document.docx | System architecture overview |
| LLD_Document.docx | Component-level implementation details |
| Final_Report.docx | Complete project findings & results |

---

## Author

**Your Name**
- ypratiksha618@gmail.com
- [LinkedIn](https://www.linkedin.com/in/pratiksha-yadav17/)
- [GitHub](https://github.com/Pratiksha-Yadav618)

---

## Acknowledgements

- Dataset from PW — Cryptocurrency Historical Prices
- Project assigned by [PW Skills](https://pwskills.com)

---

**If you found this project helpful, please give it a star!**
