CAPITAL = 50000
RISK_PERCENT = 0.01
MAX_DAILY_LOSS = -1000
LOT_SIZE = 50

daily_pnl = 0
trades_taken = 0

def calculate_sl(entry): return entry * 0.95
def calculate_position_size(entry, sl):
    risk = CAPITAL * RISK_PERCENT
    qty = int(risk / abs(entry - sl))
    return max(LOT_SIZE, (qty // LOT_SIZE) * LOT_SIZE)

def update_pnl(symbol, entry, exit, qty):
    global daily_pnl
    pnl = (exit - entry) * qty
    daily_pnl += pnl
    return pnl

def can_trade():
    return daily_pnl > MAX_DAILY_LOSS and trades_taken < 3
