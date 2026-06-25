import pandas as pd
from signals import generate_signals, get_crypto_history
from news import fetch_crypto_news
from ai import ai_decision
from risk import risk_check
import time

def run_agent():
    # Real Bitcoin price data
    prices = pd.Series(get_crypto_history("BTC-USD"))

    # Real crypto news
    headlines = fetch_crypto_news()

    # Generate quant signals
    signals = generate_signals(prices)

    # AI decision
    decision = ai_decision(signals, headlines)

    # Risk engine
    ok, msg = risk_check(decision)

    print("\n--- AGENT OUTPUT ---")
    print("Signals:", signals)
    print("Headlines:", headlines)
    print("AI Decision:", decision)
    print("Risk Check:", ok, msg)

def run_forever():
    while True:
        run_agent()
        time.sleep(60)  # run every 60 seconds

if __name__ == "__main__":
    run_forever()
