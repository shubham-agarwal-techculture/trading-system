import time
from fetcher import fetch_price
from strategy import moving_average_strategy
from execution import execute_trade
from logger import log_trade

# -------------------------------
# MAIN LOOP
# -------------------------------
while True:
    price = fetch_price()

    if price:
        signal = moving_average_strategy(price)
        execute_trade(signal, price)
        log_trade(signal, price)

    time.sleep(60)  # run every 1 minute
