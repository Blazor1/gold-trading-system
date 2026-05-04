
# 📊 Gold Trading System (XAUUSD)

## 🧾 Project Overview
This project is a Python-based algorithmic trading system designed to analyze historical gold (XAUUSD) market data and simulate trading decisions using a rule-based strategy.

The system focuses on identifying high-probability trading opportunities through trend analysis, price action, and risk management techniques. It includes a complete backtesting engine to evaluate performance over multiple years of market data.

---

## 🚀 Key Features
- 📥 Historical market data extraction using yFinance  
- 📈 Trend detection using Moving Averages (MA10 & MA50)  
- 📉 Support and Resistance level identification  
- 🕯️ Candlestick pattern recognition  
- 🤖 Automated Buy/Sell decision logic  
- 🧪 Backtesting engine (multi-year simulation)  
- 💰 Risk Management System:
  - Stop Loss (SL)
  - Take Profit (TP)
  - Partial Take Profit (profit locking)
  - Break-even protection  

---

## 🧠 Strategy Logic

### 🔵 Buy Setup
A buy trade is executed when:
- Market is in an uptrend  
- Price retraces to a support zone  
- Bullish candlestick pattern is detected  
- Momentum confirms upward movement  

---

### 🔴 Sell Setup
A sell trade is executed when:
- Market is in a downtrend  
- Price retraces to a resistance zone  
- Bearish candlestick pattern is detected  
- Momentum confirms downward movement  

---

## ⚙️ Risk Management
The system integrates strict risk control to protect capital:

- Fixed risk per trade  
- Predefined Stop Loss and Take Profit levels  
- Partial profit-taking to secure gains early  
- Break-even logic to reduce losses after profit  

---

## 🛠️ Tech Stack
- **Python**
- **Pandas**
- **NumPy**
- **yFinance**

---

## ▶️ How to Run

### 1. Install Dependencies
```bash
pip install pandas numpy yfinance
