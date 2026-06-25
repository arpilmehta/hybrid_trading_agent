import pandas as pd

import requests

def get_price_history(symbol, interval="hour"):
    url = f"https://api.robinhood.com/marketdata/forex/quotes/{symbol}/"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        # For now, return a fake list if API changes
        return [float(data.get("ask_price", 0))] * 50
    except:
        return [100] * 50

def get_crypto_history(symbol="BTC-USD", interval="5minute", span="day"):
    url = f"https://api.robinhood.com/marketdata/crypto/historicals/{symbol}/?interval={interval}&span={span}"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        prices = [float(item["close_price"]) for item in data.get("data_points", [])]
        return prices[-50:]  # last 50 points
    except:
        return [100 + i for i in range(50)]  # fallback with movement

def rsi(prices: pd.Series, period: int = 14):
    delta = prices.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def moving_average(prices: pd.Series, window: int = 20):
    return prices.rolling(window).mean()

def generate_signals(prices: pd.Series):
    signals = {}

    signals["rsi"] = rsi(prices).iloc[-1]
    signals["ma20"] = moving_average(prices, 20).iloc[-1]
    signals["ma50"] = moving_average(prices, 50).iloc[-1]

    return signals
