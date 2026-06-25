import requests

def fetch_headlines(ticker: str):
    url = f"https://finviz.com/api/news.ashx?t={ticker}"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        return [item["title"] for item in data.get("items", [])][:5]
    except:
        return []

def fetch_crypto_news():
    url = "https://min-api.cryptocompare.com/data/v2/news/?lang=EN"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        return [item["title"] for item in data.get("Data", [])][:5]
    except:
        return []

