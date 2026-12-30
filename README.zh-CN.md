# 美国行业 ETF 月度动量

[English](README.md) | 简体中文

在 11 只美国行业 ETF 中做月度轮动。策略采用 **20 日逆波动率配权**和 **10 个百分点调仓缓冲**。月末收盘后的信号在回测中按下一交易日收盘模拟成交。

## 历史模拟

2019-07-01 至 2026-12-11 · 1,874 个交易日 · 单边成本 5 bps

| 策略 | CAGR | 年化波动 | 夏普 | 最大回撤 |
|---|---:|---:|---:|---:|
| **行业 ETF 月度动量** | **15.57%** | 15.96% | **0.861** | **−15.73%** |
| SPY 买入持有 | 13.99% | 19.69% | 0.662 | −33.72% |

[放大查看矢量图](reports/equity-drawdown.svg) · [研究说明](reports/research.md) · [结果及成本 CSV](reports/summary.csv)

## 策略与研究

- 用 63、126、252 日复权收益率的算术平均给行业排序。SPY 的收盘和 50 日均线都高于其 200 日均线时，考虑配置前三名。
- 用倒数波动率分配权重，单行业目标上限 50%，再剔除非正动量的入围者。剩余份额由合格的 TLT 或 GLD 承接，SHY 兜底。
- 研究比较了 54 组调仓频率、动量周期和趋势过滤参数，并补充估波窗口、缓冲和股票池对照。扩大缓冲较窄缓冲版本降低了换手。

### 研究发现与实验过程

从[实验过程总览](reports/experiments.md)可以按顺序查看每轮假设、控制变量、结果与参数决策。完整报告包括[原始基线与模块消融](reports/original-ablation.md)、[趋势过滤对照](reports/trend-filter-experiment.md)、[54 组参数网格](reports/parameter-sensitivity.md)、[27 组估波窗口比较](reports/volatility-lookback.md)、[ETF 股票池](reports/universe-sensitivity.md)和[核心参数补充实验](reports/core-research-summary.md)。

数据为历史模拟。SPY 的权益敞口与组合不同。参数筛选使用过该段历史，独立验证需要冻结后新产生的数据。

## 本地复核

使用 Python 3.12。行情缓存保存在本地，重新下载时截止日期和历史复权价格可能变化。

```sh
python -m pip install -r requirements.txt
python -m unittest -q
python momentum.py --backtest
python backtest.py --snapshot data_cache/prices.csv
```

给最后一个命令加 `--figure reports/equity-drawdown.svg` 可用本地快照重画曲线。使用 `python momentum.py --shares` 可估算模拟整股。
