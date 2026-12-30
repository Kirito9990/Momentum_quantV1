# 美国行业 ETF 月度动量

[English](README.md) | 简体中文

在 11 只美国行业 ETF 中做月度轮动，并以次交易日收盘模拟成交。当前手动策略采用 **20 日估波、10 个百分点调仓缓冲**。原 60 日估波、5 点缓冲保留为历史对照。

## 历史模拟表现

区间为 **2019 年 7 月至 2026 年 12 月**，共 1,874 个交易日，扣除**单边 5 bps** 成本。

| 配置 | CAGR | 夏普 | 最大回撤 | 年化双边换手 | 成交日 |
|---|---:|---:|---:|---:|---:|
| **当前月度 · 20 日 / 10 点** | **15.57%** | **0.861** | −15.73% | 823.21% | 64 |
| 原月度 · 60 日 / 5 点 | 14.78% | 0.815 | −15.73% | 826.60% | 57 |
| SPY 买入持有 | 13.99% | 0.662 | −33.72% | 13.44% | 1 |

[查看净值与回撤曲线](reports/equity-drawdown.png) · [汇总 CSV](reports/summary.csv)

## 策略逻辑

1. 用 63、126、252 日复权收益的均值排序。SPY 收盘和 SMA50 均高于 SMA200 时，允许前三只行业 ETF 参与配置。
2. 按倒数波动率分配，单只行业目标不超过 50%，再剔除非正动量入围者。余量在合格的 TLT、GLD 中轮动，SHY 兜底。
3. 仅在完整月末产生信号。目标与实际权重的偏差超过缓冲时，次交易日收盘才模拟按原定方向交易。

## 研究发现

- 54 组参数实验中，单边 5 bps 下月度在 18 个同参数对照中领先 17 个。[54 组参数敏感性](reports/parameter-sensitivity.md)
- 短估波提高了权重反应速度，也增加了成交。把 20 日估波的缓冲从 5 点提高到 10 点后，年化双边换手从 874.32% 降至 823.21%，同期 CAGR 从 15.60% 小幅降至 15.57%。[核心研究汇总](reports/core-research-summary.md)
- 在固定 Top 3 下，扩展至 17、24 只 ETF 后，所测组合的夏普低于原池。[ETF 股票池研究](reports/universe-sensitivity.md)
- 历史样本曾用于筛选参数。真实样本外验证需要冻结参数后的新数据。研究使用复权价和分数份额，并假设按下一场收盘执行。[原版口径与研究方法](reports/research.md)

## 本地复核

使用 Python 3.12。行情快照留在本地。重新下载的价格和时间范围可能与报告不同。

```sh
python -m pip install -r requirements.txt
python -m unittest -q
python momentum.py --backtest
python research.py --compare-profiles --snapshot data_cache/prices.csv
```

如需查看旧参数，使用 `python momentum.py --baseline`。如需手动估股，可加 `--shares` 后输入模拟现金与持仓。
