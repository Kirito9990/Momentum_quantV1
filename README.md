# Momentum Monthly · 每月一次的行业 ETF 轮动

美股当月最后一个交易日收盘后运行一次，查看目标标的和权重。月中没有额外退出，也没有后台任务、邮件、账户连接或自动下单。

## 第一次使用

使用 Python 3.12。在项目目录打开终端，Windows PowerShell 执行

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS 使用 `python3.12 -m venv .venv`，后面的命令把 `.\.venv\Scripts\python.exe` 换成 `.venv/bin/python`。

## 每个月

```powershell
.\.venv\Scripts\python.exe momentum.py
```

程序重新下载 Yahoo Finance 公开日线，按纽约交易所日历验证完整性。只显示最新**已完成月末**的选择。月中运行仍返回上个已完成月末，原定成交日已过时不要当成新信号。

- 估算股数可加 `--shares`，按提示输入可用模拟美元现金与现有整股。不要把账户总净值填进现金栏。默认按名义价格估值，预留 0.5% 现金，买卖各按 2% 不利变动做资金缓冲，单边费率 5 bp。假设卖出资金可以复用，未模拟不同账户的结算限制。
- 查看历史可加 `--backtest`，给出同一期间的 SPY 对照。离线复核可加 `--snapshot data_cache/prices.csv`。快照属于本地缓存，每次联网成功后整份替换。
- 用 `.\.venv\Scripts\python.exe -m unittest` 验证核心规则。无需券商账号。

## 月末怎么选

1. 用 11 只美国行业 ETF 的复权收盘价计算 63、126、252 场简单收益率，取算术平均。若分别为 12%、6%、−3%，动量就是 5%。
2. 仅当月末 SPY 收盘和 50 日均线都严格高于 200 日均线时，从高到低取前三，同分沿用配置顺序。
3. 按 60 场日收益样本波动率的倒数分配，单行业目标上限 50%。分配后去掉动量不为正的项，不补第四名。
4. 剩余份额给 TLT 和 GLD 中正动量较高者。若股票未通过月末趋势条件，防御候选还须高于自身 200 日均线。均不合格则用 SHY。
5. 目标与现有权重相差超过 5 个百分点才考虑调整。信号形成于月末收盘，研究成交时点为下一交易日收盘。月内不设任何按日退出条件。

策略参数见 `src/etf_momentum/config.py`。月末选股和回测共用 `strategy.py`，行情在 `data_loader.py`，整股估算在 `sizing.py`。回测使用分数份额、零现金利息、年化 252 场、Sharpe 参考年率 2%。成交收盘重算金额，手动整股与实际成交会有偏差。两次月末之间可能持续亏损。历史样本已用于研究，无法保证未来收益或比赛表现。

[查看精简版对照结果](reports/verification.md)
