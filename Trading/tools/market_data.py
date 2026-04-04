"""
market_data.py — Unified market data fetcher for trading journal enrichment.

Sources:
  - Finnhub (free tier): float, news/catalyst
  - yfinance: gap %, RVOL (full-day approx), market condition via SPY

All functions return strings ready to drop into journal fields.
Results are cached per session to minimise API calls.
"""

import urllib.request
import json
import time
from datetime import datetime, date, timedelta
from functools import lru_cache

try:
    import yfinance as yf
    YF_AVAILABLE = True
except ImportError:
    YF_AVAILABLE = False

try:
    from config import FINNHUB_API_KEY
except ImportError:
    try:
        from Trading.tools.config import FINNHUB_API_KEY
    except ImportError:
        FINNHUB_API_KEY = None

# ── Finnhub helpers ────────────────────────────────────────────────────────────

_last_finnhub_call = 0.0
_FINNHUB_RATE_LIMIT = 1.1  # seconds between calls (free tier: 60/min)


def _finnhub_get(endpoint: str, params: dict) -> dict:
    """Make a rate-limited GET request to Finnhub and return the JSON body."""
    global _last_finnhub_call
    if not FINNHUB_API_KEY:
        return {}
    elapsed = time.time() - _last_finnhub_call
    if elapsed < _FINNHUB_RATE_LIMIT:
        time.sleep(_FINNHUB_RATE_LIMIT - elapsed)
    params['token'] = FINNHUB_API_KEY
    qs = '&'.join('%s=%s' % (k, v) for k, v in params.items())
    url = 'https://finnhub.io/api/v1/%s?%s' % (endpoint, qs)
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            _last_finnhub_call = time.time()
            return json.load(r)
    except Exception as e:
        _last_finnhub_call = time.time()
        return {}


@lru_cache(maxsize=256)
def get_float(symbol: str) -> str:
    """
    Returns float as a string like '8.5M shares' or 'Unknown'.
    Source: Finnhub /stock/profile2 → shareOutstanding (millions).
    Note: this is the CURRENT float, not historical. Fine for small-caps where
    share count rarely changes dramatically within a few months.
    """
    data = _finnhub_get('stock/profile2', {'symbol': symbol})
    val = data.get('shareOutstanding')
    if val is None:
        return 'Unknown'
    return '%.1fM shares' % val


@lru_cache(maxsize=512)
def get_catalyst(symbol: str, trade_date_str: str) -> str:
    """
    Returns the best news headline as a string, or 'Unknown'.
    Looks in a window of 2 days before and 1 day after the trade date
    (to capture pre-market news that broke before midnight).
    Source: Finnhub /company-news.
    trade_date_str: 'YYYY-MM-DD'
    """
    try:
        trade_date = datetime.strptime(trade_date_str, '%Y-%m-%d').date()
    except ValueError:
        return 'Unknown'

    from_date = (trade_date - timedelta(days=2)).strftime('%Y-%m-%d')
    to_date = (trade_date + timedelta(days=1)).strftime('%Y-%m-%d')

    items = _finnhub_get('company-news', {
        'symbol': symbol,
        'from': from_date,
        'to': to_date,
    })

    if not items:
        return 'Unknown'

    # Score each item: prefer headlines mentioning the ticker, prefer recency
    sym_upper = symbol.upper()
    scored = []
    for item in items:
        headline = item.get('headline', '').strip()
        if not headline:
            continue
        ts = item.get('datetime', 0)
        # Convert timestamp to date
        item_date = datetime.fromtimestamp(ts).date() if ts else date.min
        # Days from trade date (negative = before, positive = after)
        days_delta = (item_date - trade_date).days
        # Prefer items on or before trade date, within 2 days before
        if days_delta > 0:
            continue  # skip future news
        recency_score = -abs(days_delta)  # closer = higher score
        ticker_bonus = 10 if sym_upper in headline.upper() else 0
        scored.append((recency_score + ticker_bonus, ts, headline))

    if not scored:
        # Fall back to any item regardless of date
        scored = [(0, item.get('datetime', 0), item.get('headline', ''))
                  for item in items if item.get('headline')]

    if not scored:
        return 'Unknown'

    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    best = scored[0][2]
    # Truncate to 200 chars
    return best[:200] if len(best) > 200 else best


# ── yfinance helpers ───────────────────────────────────────────────────────────

@lru_cache(maxsize=256)
def _get_daily_history(symbol: str, from_date_str: str, to_date_str: str):
    """Cached daily OHLCV fetch via yfinance. Returns DataFrame or None."""
    if not YF_AVAILABLE:
        return None
    try:
        t = yf.Ticker(symbol)
        df = t.history(start=from_date_str, end=to_date_str, interval='1d', auto_adjust=True)
        return df if not df.empty else None
    except Exception:
        return None


def get_gain_vs_prev_close(symbol: str, trade_date_str: str) -> str:
    """
    Returns gain % from prior close as a string like '+45.2%' or 'Unknown'.
    Gain = (trade_date open - prior close) / prior close * 100.
    This is the regular-session gap (open vs prev day close), not the
    pre-market high. Labels as '(from prior close, open approx)'.
    """
    if not YF_AVAILABLE:
        return 'Unknown'
    try:
        trade_date = datetime.strptime(trade_date_str, '%Y-%m-%d').date()
    except ValueError:
        return 'Unknown'

    # Fetch ~40 days to have enough history for prev close
    from_date = (trade_date - timedelta(days=40)).strftime('%Y-%m-%d')
    to_date = (trade_date + timedelta(days=1)).strftime('%Y-%m-%d')

    df = _get_daily_history(symbol, from_date, to_date)
    if df is None or len(df) < 2:
        return 'Unknown'

    # Copy before mutating — lru_cache returns the same object every time
    df = df.copy()

    # Normalise index to date
    try:
        df.index = df.index.date
    except Exception:
        try:
            df.index = [d.date() for d in df.index]
        except Exception:
            return 'Unknown'

    if trade_date not in df.index:
        return 'Unknown'

    dates = sorted(df.index)
    pos = dates.index(trade_date)
    if pos == 0:
        return 'Unknown'

    prev_date = dates[pos - 1]
    prev_close = df.loc[prev_date, 'Close']
    trade_open = df.loc[trade_date, 'Open']

    if prev_close <= 0:
        return 'Unknown'

    gap = (trade_open - prev_close) / prev_close * 100
    sign = '+' if gap >= 0 else ''
    return '%s%.1f%% (from prior close, open approx)' % (sign, gap)


def get_gain_vs_open(symbol: str, trade_date_str: str, entry_price: float) -> str:
    """
    Returns gain from open to entry as a string like '+12.3% from open'.
    Formula: (entry_price - today_open) / today_open * 100
    Uses yfinance daily open price as the open reference.
    """
    if not YF_AVAILABLE or entry_price <= 0:
        return 'Unknown'
    try:
        trade_date = datetime.strptime(trade_date_str, '%Y-%m-%d').date()
    except ValueError:
        return 'Unknown'

    from_date = (trade_date - timedelta(days=5)).strftime('%Y-%m-%d')
    to_date = (trade_date + timedelta(days=1)).strftime('%Y-%m-%d')

    df = _get_daily_history(symbol, from_date, to_date)
    if df is None or df.empty:
        return 'Unknown'

    # Copy before mutating — lru_cache returns the same object every time
    df = df.copy()

    try:
        df.index = df.index.date
    except Exception:
        try:
            df.index = [d.date() for d in df.index]
        except Exception:
            return 'Unknown'

    if trade_date not in df.index:
        return 'Unknown'

    today_open = df.loc[trade_date, 'Open']
    if today_open <= 0:
        return 'Unknown'

    gain = (entry_price - today_open) / today_open * 100
    sign = '+' if gain >= 0 else ''
    return '%s%.1f%% from open' % (sign, gain)


def get_rvol(symbol: str, trade_date_str: str) -> str:
    """
    Returns RVOL as a string like '12.3x (full-day approx)' or 'Unknown'.
    RVOL = trade day total volume / mean of prior 30 trading days' volume.
    Note: pre-market intraday volume is not available on free tier, so this
    uses full-day volume as a proxy. Label clearly as approximation.
    """
    if not YF_AVAILABLE:
        return 'Unknown'
    try:
        trade_date = datetime.strptime(trade_date_str, '%Y-%m-%d').date()
    except ValueError:
        return 'Unknown'

    from_date = (trade_date - timedelta(days=60)).strftime('%Y-%m-%d')
    to_date = (trade_date + timedelta(days=1)).strftime('%Y-%m-%d')

    df = _get_daily_history(symbol, from_date, to_date)
    if df is None or len(df) < 5:
        return 'Unknown'

    # Copy before mutating — lru_cache returns the same object every time
    df = df.copy()

    try:
        df.index = df.index.date
    except Exception:
        try:
            df.index = [d.date() for d in df.index]
        except Exception:
            return 'Unknown'

    if trade_date not in df.index:
        return 'Unknown'

    dates = sorted(df.index)
    pos = dates.index(trade_date)
    if pos == 0:
        return 'Unknown'

    trade_vol = df.loc[trade_date, 'Volume']
    prior_vols = [df.loc[d, 'Volume'] for d in dates[max(0, pos-30):pos] if df.loc[d, 'Volume'] > 0]

    if not prior_vols or trade_vol <= 0:
        return 'Unknown'

    avg_vol = sum(prior_vols) / len(prior_vols)
    if avg_vol <= 0:
        return 'Unknown'

    rvol = trade_vol / avg_vol
    return '%.1fx (full-day vol approx)' % rvol


@lru_cache(maxsize=128)
def get_market_condition(trade_date_str: str) -> str:
    """
    Returns 'Hot', 'Cold', or 'Choppy' based on SPY daily % change.
    Hot  : SPY > +0.5% on trade date
    Cold : SPY < -0.5% on trade date
    Choppy: otherwise
    """
    if not YF_AVAILABLE:
        return 'Unknown'
    try:
        trade_date = datetime.strptime(trade_date_str, '%Y-%m-%d').date()
    except ValueError:
        return 'Unknown'

    from_date = (trade_date - timedelta(days=5)).strftime('%Y-%m-%d')
    to_date = (trade_date + timedelta(days=1)).strftime('%Y-%m-%d')

    df = _get_daily_history('SPY', from_date, to_date)
    if df is None or len(df) < 2:
        return 'Unknown'

    # Copy before mutating — lru_cache returns the same object every time
    df = df.copy()

    try:
        df.index = df.index.date
    except Exception:
        try:
            df.index = [d.date() for d in df.index]
        except Exception:
            return 'Unknown'

    if trade_date not in df.index:
        return 'Unknown'

    dates = sorted(df.index)
    pos = dates.index(trade_date)
    if pos == 0:
        return 'Unknown'

    prev_close = df.loc[dates[pos-1], 'Close']
    today_close = df.loc[trade_date, 'Close']
    if prev_close <= 0:
        return 'Unknown'

    pct = (today_close - prev_close) / prev_close * 100

    if pct > 0.5:
        return 'Hot (SPY +%.1f%%)' % pct
    elif pct < -0.5:
        return 'Cold (SPY %.1f%%)' % pct
    else:
        return 'Choppy (SPY %.1f%%)' % pct


# ── Convenience: enrich a single trade ─────────────────────────────────────────

def enrich_trade(symbol: str, trade_date_str: str, entry_price: float = 0.0) -> dict:
    """
    Returns a dict of all fields that can be auto-filled for a trade.
    """
    print('  Fetching data for %s on %s...' % (symbol, trade_date_str), end=' ', flush=True)
    result = {}

    result['Float'] = get_float(symbol)
    result['Catalyst'] = get_catalyst(symbol, trade_date_str)
    result['Gain vs Prior Close'] = get_gain_vs_prev_close(symbol, trade_date_str)
    result['RVOL'] = get_rvol(symbol, trade_date_str)
    result['Market Condition'] = get_market_condition(trade_date_str)
    if entry_price > 0:
        result['Gain vs Open'] = get_gain_vs_open(symbol, trade_date_str, entry_price)
    else:
        result['Gain vs Open'] = 'Unknown'

    print('done.')
    return result


if __name__ == '__main__':
    # Quick smoke test
    print('Testing market_data.py...')
    r = enrich_trade('SKYQ', '2026-04-02')
    for k, v in r.items():
        print('  %s: %s' % (k, v))
    print('\nget_gain_vs_prev_close spot check:')
    print('  %s' % get_gain_vs_prev_close('SKYQ', '2026-04-02'))
