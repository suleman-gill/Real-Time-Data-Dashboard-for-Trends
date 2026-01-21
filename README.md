# 📈 Real-Time Data Dashboard for Trends

A comprehensive web application for visualizing and forecasting real-time trends across Stocks, Cryptocurrency, and Weather data. Built with Python using the Streamlit framework.

## 🚀 Features

- **Live Market Data:** Real-time price tracking for major Stocks and Cryptocurrencies via `yfinance`.
- **Interactive Charts:** Detailed Candlestick and Scatter plots powered by `Plotly`.
- **Trend Prediction:** Future price forecasting using the **ARIMA** (AutoRegressive Integrated Moving Average) model.
- **Weather Insights:** Real-time weather monitoring for cities worldwide.
- **Dynamic Alerts:** Visual alerts when price changes exceed user-defined thresholds.
- **Live Updates:** Automatic data refresh mode with customizable refresh rates.
- **Data Export:** Download historical data as CSV for offline analysis.

## 🛠️ Tech Stack

- **Framework:** [Streamlit](https://streamlit.io/)
- **Data Analysis:** [Pandas](https://pandas.pydata.org/)
- **Visualization:** [Plotly](https://plotly.com/python/)
- **Financial Data:** [yfinance](https://github.com/ranaroussi/yfinance)
- **Time Series Forecasting:** [Statsmodels](https://www.statsmodels.org/) (ARIMA)
- **Weather API:** [wttr.in](https://wttr.in/)

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/real-time-trend-dashboard.git
cd real-time-trend-dashboard
```

### 2. Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app.py
```

## 📊 Usage

1. **Select Category:** Use the sidebar to choose between **Stocks**, **Crypto**, or **Weather**.
2. **Configure Ticker:** Select a specific asset (e.g., AAPL or BTC-USD) and choose the desired time range and interval.
3. **Analyze:** View the live interactive chart and metrics.
4. **Forecast:** Scroll to the "Trend Prediction" section, select the forecast period, and click "Generate Forecast".
5. **Download:** Export the current dataset using the "Download Data as CSV" button.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
