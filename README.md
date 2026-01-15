# PSX_STOCK_PRICE

# Pakistan Stock Exchange (PSX) Auto ML Trading System

This project is a **fully automated ML trading system** for the Pakistan Stock Exchange (PSX).  
It loads multiple CSV files for different companies, trains a **Random Forest model** to predict next-day returns, and evaluates a simple risk-managed trading strategy.

---

## Features

- ✅ Automatically loads **all CSV files** from a folder.
- ✅ Generates **returns** from closing prices if missing.
- ✅ Selects **numeric features only** for machine learning.
- ✅ Handles **missing values** using median imputation.
- ✅ Fully robust to **non-numeric columns** and future CSV updates.
- ✅ Implements a **Random Forest classifier** for predicting stock movement.
- ✅ Backtests a simple **strategy with stop-loss, take-profit, and equity tracking**.
- ✅ Calculates **trade metrics**: win rate, avg trade return, max drawdown, and total return.

---

## Requirements

```bash
pip install pandas numpy scikit-learn
