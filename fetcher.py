from config import ALPHA_VANTAGE_API_KEY
import requests

# -------------------------------
# FETCH DATA
# -------------------------------

API_KEY = ALPHA_VANTAGE_API_KEY  # from Alpha Vantage
SYMBOL = "IBM"


def fetch_price():
    url = f"https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_INTRADAY",
        "symbol": SYMBOL,
        "interval": "1min",
        "apikey": API_KEY,
    }

    response = requests.get(url, params, timeout=100)
    print(f"response: {response}")
    data = response.json()
    print(f"data: {data}")

    try:
        ts = data["Time Series (1min)"]
        latest_time = list(ts.keys())[0]
        price = float(ts[latest_time]["4. close"])
        return price
    except:
        print("Error fetching data")
        return None
