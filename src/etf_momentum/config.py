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
VOL_WINDOW = 60
FAST, SLOW = 50, 200
TOP_K, CAP = 3, 0.50
BUFFER = 0.05
FEE = 0.0005
RISK_FREE, YEAR = 0.02, 252
CASH_RESERVE, GAP_BUFFER = 0.005, 0.02

# Active monthly settings. VOL_WINDOW and BUFFER retain the archived baseline.
ACTIVE_VOL_WINDOW, ACTIVE_BUFFER = 20, 0.10

# Fixed research scenarios.
STUDY_COST_BPS = (0, 5, 10, 20)
STUDY_SHORT_WINDOWS = (58, 116, 232)
STUDY_LONG_WINDOWS = (65, 130, 258)
STUDY_BIWEEK_ANCHOR = "2019-06-28"
STUDY_REGIMES = {
    "Earlier": ("2019-07-01", "2022-12-31"),
    "Later": ("2023-01-01", None),
    "COVID crash and rebound": ("2020-02-19", "2020-06-30"),
    "2022 stock-bond selloff": ("2022-01-01", "2022-12-31"),
    "2023–24": ("2023-01-01", "2024-12-31"),
}
STUDY_SPY_WEIGHT = 0.70
