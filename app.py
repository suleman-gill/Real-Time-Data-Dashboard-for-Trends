import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import yfinance as yf
from datetime import datetime, timedelta
from statsmodels.tsa.arima.model import ARIMA
import time
import requests

# Page Config
st.set_page_config(page_title="Real-Time Trend Dashboard", layout="wide")

# Function to fetch data
def fetch_data(ticker, period, interval):
    try:
        t = yf.Ticker(ticker)
        data = t.history(period=period, interval=interval)
        return data
    except Exception as e:
        st.error(f"Data Fetch Error: {e}")
        return pd.DataFrame()

# Function to fetch weather (wttr.in)
def fetch_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()
        current = data['current_condition'][0]
        return {
            "temp": current['temp_C'],
            "desc": current['weatherDesc'][0]['value'],
            "humidity": current['humidity'],
            "wind": current['windspeedKmph']
        }
    except:
        return None

# Function to generate prediction
def generate_forecast(data, steps):
    try:
        # ARIMA Model (p,d,q)
        model = ARIMA(data['Close'], order=(5,1,0))
        model_fit = model.fit()
        forecast = model_fit.forecast(steps=steps)
        return forecast
    except Exception as e:
        st.error(f"Prediction Error: {e}")
        return None

# Sidebar
st.sidebar.title("📈 Dashboard Settings")
live_update = st.sidebar.toggle("Live Updates", value=False)
refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 5, 60, 10) if live_update else 0
asset_type = st.sidebar.selectbox("Select Category", ["Stocks", "Crypto", "Weather"])

if asset_type == "Weather":
    city = st.sidebar.text_input("Enter City", "London")
    st.title(f"☀️ Real-Time Weather: {city}")
    weather = fetch_weather(city)
    if weather:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Temperature", f"{weather['temp']}°C")
        col2.metric("Condition", weather['desc'])
        col3.metric("Humidity", f"{weather['humidity']}%")
        col4.metric("Wind Speed", f"{weather['wind']} km/h")
        
        # Simple alert
        if int(weather['temp']) > 35:
            st.warning("🔥 Heatwave Alert!")
        elif int(weather['temp']) < 0:
            st.info("❄️ Freezing Alert!")
    else:
        st.error("Failed to fetch weather data.")
    
    if live_update:
        time.sleep(refresh_rate)
        st.rerun()

else:
    ticker_list = ["AAPL", "GOOGL", "MSFT", "TSLA", "NVDA", "AMZN"] if asset_type == "Stocks" else ["BTC-USD", "ETH-USD", "SOL-USD", "BNB-USD", "DOGE-USD"]
    ticker = st.sidebar.selectbox("Select Ticker", ticker_list)
    time_period = st.sidebar.selectbox("Time Period", ["1d", "5d", "1mo", "6mo", "1y", "max"], index=2)
    interval = st.sidebar.selectbox("Interval", ["1m", "2m", "5m", "15m", "30m", "60m", "90m", "1h", "1d", "5d", "1wk", "1mo", "3mo"], index=8)

    # Main Header
    st.title(f"🚀 Real-Time {asset_type} Trend Dashboard")
    st.subheader(f"Analyzing {ticker}")

    # Data Fetching
    data = fetch_data(ticker, time_period, interval)

    if not data.empty:
        # Metrics calculation
        last_price = float(data['Close'].iloc[-1])
        prev_price = float(data['Close'].iloc[-2]) if len(data) > 1 else last_price
        change = last_price - prev_price
        pct_change = (change / prev_price) * 100 if prev_price != 0 else 0

        # Metrics Display
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Current Price", f"${last_price:,.2f}", f"{change:+.2f} ({pct_change:+.2f}%)")
        col2.metric("High (Period)", f"${float(data['High'].max()):,.2f}")
        col3.metric("Low (Period)", f"${float(data['Low'].min()):,.2f}")
        
        # Alert Logic
        alert_threshold = st.sidebar.number_input("Alert Threshold (%)", 1.0, 10.0, 2.0)
        if abs(pct_change) > alert_threshold:
            col4.warning(f"⚠️ Price Change > {alert_threshold}%!")
        else:
            col4.success("✅ Price Stable")

        # Live Chart
        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=data.index,
                        open=data['Open'],
                        high=data['High'],
                        low=data['Low'],
                        close=data['Close'], name='Market Data'))
        fig.update_layout(title=f"{ticker} Live Chart", xaxis_title="Time", yaxis_title="Price", height=600)
        st.plotly_chart(fig, use_container_width=True)

        # Prediction Section
        st.divider()
        st.header("🔮 Trend Prediction (ARIMA)")
        forecast_steps = st.slider("Forecast Steps", 1, 30, 7)
        
        if st.button("Generate Forecast"):
            with st.spinner("Calculating forecast..."):
                forecast = generate_forecast(data, forecast_steps)
                if forecast is not None:
                    # Create future dates
                    last_date = data.index[-1]
                    # Approximation of frequency
                    if 'd' in interval:
                        freq = 'D'
                    elif 'h' in interval:
                        freq = 'H'
                    else:
                        freq = 'T' # Minutes
                    
                    future_dates = pd.date_range(start=last_date + timedelta(seconds=1), periods=forecast_steps, freq=freq)
                    
                    forecast_df = pd.DataFrame({'Date': future_dates, 'Forecast': [float(x) for x in forecast]})
                    
                    # Plot prediction
                    fig_pred = go.Figure()
                    fig_pred.add_trace(go.Scatter(x=data.index[-20:], y=[float(x) for x in data['Close'][-20:]], name='Historical (Recent)'))
                    fig_pred.add_trace(go.Scatter(x=future_dates, y=[float(x) for x in forecast], name='Forecast', line=dict(dash='dash', color='orange')))
                    fig_pred.update_layout(title="Future Price Prediction", xaxis_title="Time", yaxis_title="Price")
                    st.plotly_chart(fig_pred, use_container_width=True)
                    
                    st.write("Forecasted Values:")
                    st.dataframe(forecast_df)

        # Report Section
        st.divider()
        st.header("📊 Download Reports")
        csv = data.to_csv().encode('utf-8')
        st.download_button(
            label="Download Data as CSV",
            data=csv,
            file_name=f'{ticker}_report.csv',
            mime='text/csv',
        )

        # Live Update Rerun
        if live_update:
            time.sleep(refresh_rate)
            st.rerun()
    else:
        st.error("No data found for the selected ticker/period.")
