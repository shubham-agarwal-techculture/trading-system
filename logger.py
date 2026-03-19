# -------------------------------
# LOGGING
# -------------------------------

import pandas as pd
from datetime import datetime


def log_trade(signal, price):
    df = pd.DataFrame([{"time": datetime.now(), "signal": signal, "price": price}])

    df.to_csv("trades.csv", mode="a", header=False, index=False)
