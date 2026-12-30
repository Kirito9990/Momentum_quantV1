"""单一月度策略，保留原行业轮动的月末参数。"""
from pathlib import Path

SECTORS = ("XLK", "XLV", "XLF", "XLE", "XLY", "XLP", "XLI", "XLB", "XLRE", "XLU", "XLC")
DEFENSIVE = ("TLT", "GLD")
ASSETS = (*SECTORS, "SHY", *DEFENSIVE)
MONTHLY_ETFS = ("SPY", *ASSETS)
DATA_START_DATE = "2018-06-19"
EVALUATION_START = "2019-07-01"
MONTHLY_CACHE = Path(__file__).resolve().parents[2] / "data_cache" / "prices.csv"

LOOKBACKS = (63, 126, 252)
FAST, SLOW = 50, 200
TOP_K, CAP = 3, 0.50
FEE = 0.0005
RISK_FREE, YEAR = 0.02, 252
CASH_RESERVE, GAP_BUFFER = 0.005, 0.02

ACTIVE_VOL_WINDOW, ACTIVE_BUFFER = 20, 0.10
