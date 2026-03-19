# -------------------------------
# STRATEGY (Moving Average)
# -------------------------------
prices = []


def moving_average_strategy(price):
    prices.append(price)

    if len(prices) < 5:
        return "HOLD"

    short_ma = sum(prices[-3:]) / 3
    long_ma = sum(prices[-5:]) / 5

    if short_ma > long_ma:
        return "BUY"
    elif short_ma < long_ma:
        return "SELL"
    else:
        return "HOLD"
