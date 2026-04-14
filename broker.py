from kiteconnect import KiteConnect
import os

kite = KiteConnect(api_key=os.getenv("API_KEY"))
kite.set_access_token(os.getenv("ACCESS_TOKEN"))

def place_order(symbol, qty, side="BUY"):
    return kite.place_order(
        tradingsymbol=symbol,
        exchange="NFO",
        transaction_type=side,
        quantity=qty,
        order_type="MARKET",
        product="MIS"
    )

def get_ltp(symbol):
    return kite.ltp(f"NFO:{symbol}")[f"NFO:{symbol}"]['last_price']
