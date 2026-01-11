def decision_gate(analysis):
    if analysis.confidence < 0.75:
        return None

    return {
        "symbol": "NIFTY",
        "side": "SELL" if analysis.direction == "bearish" else "BUY",
        "quantity": 1
    }
