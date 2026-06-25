def risk_check(decision, max_position_pct=0.10):
    """
    Basic risk engine.
    """

    if decision["action"] not in ["BUY", "SELL", "HOLD"]:
        return False, "Invalid action"

    # Later we will check portfolio size, exposure, etc.
    return True, "OK"
