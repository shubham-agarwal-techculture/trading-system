                ┌──────────────────────┐
                │   Market Data API    │
                │ (Alpha Vantage etc.) │
                └─────────┬────────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │   Data Module        │
                │ fetch_data.py        │
                └─────────┬────────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │   Strategy Module    │
                │ moving_average.py    │
                └─────────┬────────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │   Signal Module      │
                │ generate_signal.py   │
                └─────────┬────────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │   Execution Module   │
                │ place_order.py       │
                └─────────┬────────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │ Logging & Monitoring │
                │ trades.csv           │
                └──────────────────────┘
