from data import get_data
from strategy import apply_strategy, smart_entry
from options import get_option_symbol
from trade_manager import monitor_trade
from broker import place_order, get_ltp
from risk import *
from utils import log

import time
from datetime import datetime, time as dtime

def is_trading_time():
    now = datetime.now().time()
    return (dtime(9,20) <= now <= dtime(11,0)) or (dtime(13,30) <= now <= dtime(15,15))

def run():
    global trades_taken

    while True:
        if not is_trading_time():
            time.sleep(60)
            continue

        df = get_data()
        signal = apply_strategy(df)

        if signal and can_trade():
            if not smart_entry(df):
                log("Rejected: weak volume/price action")
                continue

            price = df.iloc[-1]['close']
            symbol = get_option_symbol(price, signal)

            entry_price = get_ltp(symbol)
            sl = calculate_sl(entry_price)
            qty = calculate_position_size(entry_price, sl)

            place_order(symbol, qty)
            log(f"{signal} {symbol} Qty:{qty}")

            exit_price = monitor_trade(symbol, entry_price)

            pnl = update_pnl(symbol, entry_price, exit_price, qty)
            log(f"PnL: {pnl} | Daily: {daily_pnl}")

        time.sleep(300)

if __name__ == "__main__":
    run()
