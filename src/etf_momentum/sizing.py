"""只计算手动模拟股数，不连接账户。"""
from decimal import Decimal
from fractions import Fraction
import re

from . import config as cfg


def parse_holdings(value: str, tickers: tuple[str, ...] = cfg.MONTHLY_ETFS) -> dict[str, int]:
    """Parse long-only whole-share holdings without querying an account."""
    holdings: dict[str, int] = {}
    if not value.strip():
        return holdings
    for item in value.split(","):
        symbol, separator, shares = item.strip().upper().partition(":")
        if (not separator or symbol not in tickers or symbol in holdings
                or not re.fullmatch(r"[0-9]+", shares.strip())):
            raise ValueError("Use unique ETF:shares entries, e.g. SPY:100,SHY:200")
        holdings[symbol] = int(shares)
    return holdings


def estimate(weights, closes, cash, holdings, *, buffer=cfg.ACTIVE_BUFFER):
    if not cash.is_finite() or cash < 0:
        raise ValueError("请使用非负的模拟现金美元值")
    tickers = sorted(set(weights.index) | set(holdings))
    prices = {s: Decimal(str(closes[s])) for s in tickers}
    nav = cash + sum(prices[s] * n for s, n in holdings.items())
    if nav <= 0:
        raise ValueError("现金和持仓不能同时为零")
    fee, reserve, cushion, buffer = map(lambda v: Decimal(str(v)),
                                        (cfg.FEE, cfg.CASH_RESERVE, cfg.GAP_BUFFER, buffer))
    total = sum(Decimal(str(w)) for w in weights)
    changes = {}
    for s in tickers:
        weight = Decimal(str(weights.get(s, 0.))) / total
        old = holdings.get(s, 0)
        gap = weight - old * prices[s] / nav
        target = int(nav * (1 - reserve) * weight // prices[s])
        if abs(gap) > buffer + Decimal("1e-12") and (target - old) * gap > 0:
            changes[s] = target - old
    sales = sum(-n * prices[s] for s, n in changes.items() if n < 0)
    buys = sum(n * prices[s] for s, n in changes.items() if n > 0)
    available = max(Decimal(0), cash + sales * (1 - cushion) * (1 - fee) - nav * reserve)
    cost = buys * (1 + cushion) * (1 + fee)
    scale = Fraction(available) / Fraction(cost) if cost > available else Fraction(1)
    return {s: n if n < 0 else int(n * scale) for s, n in changes.items() if n < 0 or int(n * scale)}
