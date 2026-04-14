import ta

def apply_strategy(df):
    df['EMA20'] = ta.trend.ema_indicator(df['close'], 20)
    df['EMA50'] = ta.trend.ema_indicator(df['close'], 50)

    latest = df.iloc[-1]

    if latest['close'] > latest['EMA20'] > latest['EMA50']:
        return "BUY"
    if latest['close'] < latest['EMA20'] < latest['EMA50']:
        return "SELL"

    return None

def volume_spike(df):
    latest = df.iloc[-1]
    avg_volume = df['volume'].rolling(20).mean().iloc[-1]
    return latest['volume'] > 1.5 * avg_volume

def volume_price_action(df):
    latest = df.iloc[-1]
    body = abs(latest['close'] - latest['open'])
    range_ = latest['high'] - latest['low']
    if range_ == 0:
        return False
    return (body / range_) > 0.6 and volume_spike(df)

def breakout_confirmation(df):
    latest = df.iloc[-1]
    prev = df.iloc[-2]
    return (latest['close'] > prev['high'] or latest['close'] < prev['low']) and latest['volume'] > prev['volume']

def rejection_candle(df):
    latest = df.iloc[-1]
    upper_wick = latest['high'] - max(latest['open'], latest['close'])
    lower_wick = min(latest['open'], latest['close']) - latest['low']
    body = abs(latest['close'] - latest['open'])
    return upper_wick > body * 2 or lower_wick > body * 2

def smart_entry(df):
    if not volume_spike(df):
        return False
    if not volume_price_action(df):
        return False
    if not breakout_confirmation(df):
        return False
    if rejection_candle(df):
        return False
    return True
