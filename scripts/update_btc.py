"""
Update crypto/data/btc_daily.csv with new BTC price data from CoinGecko.

Reads the last date in the CSV, fetches daily OHLCV data for all missing
dates up to (and including) yesterday UTC, then appends new rows.
"""
import csv
import json
import sys
import time
import requests
from datetime import datetime, timezone, timedelta
from pathlib import Path

CSV_PATH = Path('crypto/data/btc_daily.csv')
COINGECKO_URL = 'https://api.coingecko.com/api/v3/coins/bitcoin/market_chart'
OHLC_URL = 'https://api.coingecko.com/api/v3/coins/bitcoin/ohlc'

# The daily CSV holds one 00:00 UTC snapshot per day, so it misses intraday lows.
# The halving table's current-cycle trough needs the real low, and it must never
# move back up once a lower price has printed, so we keep a running minimum here.
CYCLE_LOW_PATH = Path('crypto/data/btc_cycle_low.json')
CYCLE_PEAK_DATE = '2025-10-07'  # 4th-cycle peak; only lows after it count


def read_last_date() -> str:
    with open(CSV_PATH, newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    return rows[-1]['date'].strip() if rows else '2013-01-01'


def fetch_daily(days: int) -> dict:
    params = {'vs_currency': 'usd', 'days': days, 'interval': 'daily'}
    for attempt in range(3):
        try:
            resp = requests.get(COINGECKO_URL, params=params, timeout=30)
            if resp.status_code == 429:
                wait = 60 * (attempt + 1)
                print(f'Rate-limited, waiting {wait}s...', flush=True)
                time.sleep(wait)
                continue
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            print(f'Request error (attempt {attempt + 1}): {e}', flush=True)
            if attempt == 2:
                raise
            time.sleep(10)
    return {}


def update_cycle_low():
    """Lower the stored current-cycle intraday low if CoinGecko OHLC shows a new one."""
    try:
        stored = json.loads(CYCLE_LOW_PATH.read_text(encoding='utf-8'))
    except (FileNotFoundError, ValueError):
        stored = None
    try:
        resp = requests.get(OHLC_URL, params={'vs_currency': 'usd', 'days': 30}, timeout=30)
        resp.raise_for_status()
        candles = resp.json()  # [close_time_ms, open, high, low, close], 4-hour candles
    except (requests.RequestException, ValueError) as e:
        print(f'Cycle low: OHLC fetch failed, keeping stored value ({e})', flush=True)
        return
    best = None
    for ts, _o, _h, low, _c in candles:
        # timestamp is the candle close; date the low by the candle's start
        date_str = datetime.fromtimestamp(ts / 1000 - 4 * 3600, tz=timezone.utc).strftime('%Y-%m-%d')
        if date_str <= CYCLE_PEAK_DATE or not low or low <= 0:
            continue
        if best is None or low < best[1]:
            best = (date_str, low)
    if best is None:
        return
    if stored and stored.get('price') and stored['price'] <= best[1]:
        print(f"Cycle low unchanged: {stored['date']} ${stored['price']:,}", flush=True)
        return
    new = {'date': best[0], 'price': round(best[1], 2),
           'source': 'CoinGecko OHLC (4h candles), running minimum since the cycle peak',
           'cycle_peak_date': CYCLE_PEAK_DATE}
    CYCLE_LOW_PATH.write_text(json.dumps(new, indent=2) + '\n', encoding='utf-8')
    print(f"Cycle low updated: {new['date']} ${new['price']:,}", flush=True)


def main():
    update_cycle_low()
    last_date_str = read_last_date()
    print(f'Last date in CSV: {last_date_str}', flush=True)

    last_date = datetime.strptime(last_date_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)
    today_utc = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_str = (today_utc - timedelta(days=1)).strftime('%Y-%m-%d')

    if last_date_str >= yesterday_str:
        print('Already up to date.', flush=True)
        sys.exit(0)

    days_needed = (today_utc - last_date).days + 2  # +2 for buffer
    print(f'Fetching {days_needed} days from CoinGecko...', flush=True)

    data = fetch_daily(days_needed)
    if not data or 'prices' not in data:
        print('Failed to fetch data.', flush=True)
        sys.exit(1)

    # Build date-keyed lookups for volume and market cap
    vol_by_date = {
        datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime('%Y-%m-%d'): v
        for ts, v in data.get('total_volumes', [])
    }
    mc_by_date = {
        datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime('%Y-%m-%d'): mc
        for ts, mc in data.get('market_caps', [])
    }

    new_rows = []
    for ts, price in data['prices']:
        date_str = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime('%Y-%m-%d')
        if date_str <= last_date_str:
            continue
        if date_str > yesterday_str:
            continue  # skip today — candle is incomplete
        new_rows.append({
            'date': date_str,
            'open_price_usd': round(price, 2),
            'total_volume_usd': int(vol_by_date.get(date_str, 0)),
            'market_cap_usd': int(mc_by_date.get(date_str, 0)),
        })

    if not new_rows:
        print('No new rows to append.', flush=True)
        sys.exit(0)

    new_rows.sort(key=lambda r: r['date'])

    with open(CSV_PATH, 'a', newline='') as f:
        writer = csv.DictWriter(
            f, fieldnames=['date', 'open_price_usd', 'total_volume_usd', 'market_cap_usd']
        )
        for row in new_rows:
            writer.writerow(row)

    print(f'Appended {len(new_rows)} rows: {new_rows[0]["date"]} ~ {new_rows[-1]["date"]}', flush=True)


if __name__ == '__main__':
    main()
