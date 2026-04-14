import time
from broker import get_ltp, place_order

def monitor_trade(symbol, entry_price):
    sl = entry_price * 0.95
    target = entry_price * 1.1
    trailing_sl = sl

    while True:
        ltp = get_ltp(symbol)
        if ltp > entry_price:
            trailing_sl = max(trailing_sl, ltp * 0.97)

        if ltp <= trailing_sl or ltp >= target:
            place_order(symbol, 50, "SELL")
            return ltp

        time.sleep(2)
