import json

def ai_decision(signals, headlines):
    """
    Placeholder AI logic.
    Later we replace this with a real LLM call.
    """

    rsi = signals["rsi"]
    ma20 = signals["ma20"]
    ma50 = signals["ma50"]

    # Simple logic for now
    if rsi < 30 and ma20 > ma50:
        action = "BUY"
    elif rsi > 70 and ma20 < ma50:
        action = "SELL"
    else:
        action = "HOLD"

    return {
        "action": action,
        "confidence": 0.5,
        "reason": f"RSI={rsi:.2f}, MA20={ma20:.2f}, MA50={ma50:.2f}, headlines={headlines[:2]}"
    }
