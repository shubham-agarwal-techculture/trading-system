# -------------------------------
# EXECUTION (Paper Trading)
# -------------------------------
def execute_trade(signal, price):
    if signal == "BUY":
        print(f"🟢 BUY at {price}")
    elif signal == "SELL":
        print(f"🔴 SELL at {price}")
    else:
        print("⚪ HOLD")
