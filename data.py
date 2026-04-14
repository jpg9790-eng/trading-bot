from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import pandas as pd
import os

kite = KiteConnect(api_key=os.getenv("API_KEY"))
kite.set_access_token(os.getenv("ACCESS_TOKEN"))

def get_data():
    return pd.DataFrame(kite.historical_data(
        256265,
        datetime.now() - timedelta(days=2),
        datetime.now(),
        "5minute"
    ))
