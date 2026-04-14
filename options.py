from datetime import datetime, timedelta

def get_next_expiry():
    today = datetime.now()
    days_ahead = 3 - today.weekday()
    if days_ahead <= 0:
        days_ahead += 7
    return (today + timedelta(days=days_ahead)).strftime("%d%b").upper()

def get_option_symbol(price, signal):
    strike = round(price / 50) * 50
    expiry = get_next_expiry()
    return f"NIFTY{expiry}{strike}{'CE' if signal=='BUY' else 'PE'}"
