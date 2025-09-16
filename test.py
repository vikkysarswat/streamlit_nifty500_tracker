import upstox_client
from datetime import date
import pandas as pd
import cred

# Configure client
configuration = upstox_client.Configuration()
configuration.access_token = cred.up_access_token
api_client = upstox_client.ApiClient(configuration)

history_api = upstox_client.HistoryV3Api(api_client)

# Reliance instrument_key (you can confirm from master contracts)
instrument_key = "NSE_EQ|INE002A01018"

# Fetch daily candles from 1st Jan 2024 till today
response = history_api.get_historical_candle_data1(
    instrument_key=instrument_key,
    unit="days",        # ✅ must be plural
    interval=1,         # ✅ only 1 allowed for days
    to_date=str(date.today()),
    from_date="2024-01-01"
)

# Convert to DataFrame
df = pd.DataFrame(
    response.data.candles,
    columns=["timestamp", "open", "high", "low", "close", "volume", "open_interest"]
)

print(df.tail())
