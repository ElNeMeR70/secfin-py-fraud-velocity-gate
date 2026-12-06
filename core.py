"""secfin-py-fraud-velocity-gate — Sliding time-window transaction count and cumulative amount velocity fraud scorer."""
def check_velocity(timestamps_amounts, now_sec, window_sec=3600, max_tx=5, max_sum=10000):
    recent = [amt for ts, amt in timestamps_amounts if now_sec - ts <= window_sec]
    return {'tx_count': len(recent), 'sum': sum(recent), 'block': len(recent) > max_tx or sum(recent) > max_sum}
