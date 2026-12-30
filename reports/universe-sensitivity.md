# ETF 股票池敏感性分析

> 历史研究记录。文中的参数变体用于实验对照。仓库的公开运行入口使用现行 20 日估波、10 个百分点缓冲。 [研究过程索引](experiments.md)

**这次扩池未改善原月度策略。** 细分行业扩大了可交易的动量机会，实际持仓也更集中于相近风险敞口。宽基和风格基金对扩展组有些改善，原 11 只行业 ETF 组的全期净收益和夏普仍领先。

## 同期对照

共同模拟区间为 **2019-07-01 至 2026-12-11**，共 1,874 个交易日、90 次月末目标。单边交易成本为 5 bps。三组都用原来的市场过滤、正动量 Top 3、逆波动配权、50% 单 ETF 目标上限、5 个百分点缓冲和次场收盘成交。只有权益候选池不同。

| 指标 | A 原行业池 | B 细分行业 | C 综合拓展 |
|---|---:|---:|---:|
| 权益 ETF 数量 | 11 | 17 | 24 |
| 累计净收益 | **178.67%** | 66.69% | 80.75% |
| CAGR | **14.78%** | 7.11% | 8.29% |
| 年化波动率 | **16.04%** | 19.88% | 20.10% |
| Sharpe Ratio | **0.815** | 0.344 | 0.397 |
| 最大回撤 | **−15.73%** | −27.84% | −27.90% |
| 年化双边换手率 | **826.60%** | 1,047.15% | 1,019.25% |
| 累计交易成本 / 初始净值 | **5.40%** | 5.45% | 5.52% |
| 成交日 | **57** | 66 | 61 |

三组另外共用 SHY、TLT、GLD 防御资产。数量不包括这三只，SPY 只在 C 作为可持有 ETF。累计成本为整段实际模拟扣费除以初始净值，和各日成交额相对当日净值计算的双边换手含义不同。原 Baseline 的月末权重、逐日账本和原报告的收益、夏普、回撤均复现。

## 完整候选池

A 由首 11 行组成。B 包含 A 加 B 的 6 行。C 包含 B 加 C 的 7 行。名称使用发行人现行或通用基金名，历史模拟使用实际基金价格。

| 首次加入 | 代码 | 基金名称 | 类别 |
|---|---|---|---|
| A | XLK | Technology Select Sector SPDR ETF | 信息技术 |
| A | XLV | Health Care Select Sector SPDR ETF | 医疗保健 |
| A | XLF | Financial Select Sector SPDR ETF | 金融 |
| A | XLE | Energy Select Sector SPDR ETF | 能源 |
| A | XLY | Consumer Discretionary Select Sector SPDR ETF | 非必需消费 |
| A | XLP | Consumer Staples Select Sector SPDR ETF | 必需消费 |
| A | XLI | Industrial Select Sector SPDR ETF | 工业 |
| A | XLB | Materials Select Sector SPDR ETF | 材料 |
| A | XLRE | Real Estate Select Sector SPDR ETF | 房地产 |
| A | XLU | Utilities Select Sector SPDR ETF | 公用事业 |
| A | XLC | Communication Services Select Sector SPDR ETF | 通信服务 |
| B | XSD | State Street SPDR S&P Semiconductor ETF | 半导体 |
| B | XBI | State Street SPDR S&P Biotech ETF | 生物技术 |
| B | KBE | State Street SPDR S&P Bank ETF | 银行 |
| B | KIE | State Street SPDR S&P Insurance ETF | 保险 |
| B | XSW | State Street SPDR S&P Software & Services ETF | 软件与服务 |
| B | REZ | iShares Residential and Multisector Real Estate ETF | 美国住宅、医疗及自助仓储房地产 |
| C | SPY | State Street SPDR S&P 500 ETF Trust | 美国宽基／大盘 |
| C | MDY | State Street SPDR S&P MidCap 400 ETF Trust | 美国中盘 |
| C | IWM | iShares Russell 2000 ETF | 美国小盘 |
| C | VUG | Vanguard Morningstar Growth ETF | 美国大盘成长 |
| C | VTV | Vanguard Morningstar Value ETF | 美国大盘价值 |
| C | USMV | iShares MSCI USA Min Vol Factor ETF | 美国低波动 |
| C | QUAL | iShares MSCI USA Quality Factor ETF | 美国质量因子 |

发行人分类参见 [State Street 11 行业](https://www.ssga.com/us/en/individual/capabilities/equities/sector-investing/select-sector-etfs)、[State Street 细分行业](https://www.ssga.com/us/en/institutional/capabilities/equities/sector-investing/sector-and-industry-etfs)、[REZ](https://www.ishares.com/us/products/239545/ishares-residential-and-multisector-real-estate-etf)、[SPY](https://www.ssga.com/us/en/intermediary/capabilities/spdr-core-equity-etfs/spy-sp-500)、[MDY](https://www.ssga.com/us/en/institutional/etfs/state-street-spdr-sp-midcap-400-etf-trust-mdy)、[IWM](https://www.ishares.com/us/products/239710/ishares-russell-2000-etf)、[VUG](https://advisors.vanguard.com/investments/products/vug/vanguard-morningstar-growth-etf)、[VTV](https://advisors.vanguard.com/investments/products/vtv/vanguard-value-etf)、[USMV](https://www.ishares.com/us/products/239695/ishares-msci-usa-value-factor-etf)、[QUAL](https://www.ishares.com/us/products/256101/ishares-msci-usa-quality-factor-etf-qual)。

在查看策略绩效之前，每个预设类别选一只覆盖相应美国权益的成熟指数 ETF，排除海外主题、杠杆、反向和单股 ETF。用回测开始前 60 场的收盘价乘成交量估算日成交额，要求中位数至少 **100 万美元**。13 只均通过，最低两只为 REZ 约 173 万美元及 XSW 约 279 万美元。这是固定名单的最低流动性筛查，没有遍历同类基金、按收益排名或事后换人。

原池、防御资产和 SPY 使用固定归档。新增基金从 Yahoo 单独下载同区间的完整复权历史，逐场核对日历。三组都使用同一份归档 SPY 序列作门槛，C 用它计算 SPY 的持仓收益。没有向上市前填价。入选前至少需连续 253 个有效收盘价，满足 252 场收益回看及 60 场波动率。此次新增资产在历史快照起点均已有报价，首个模拟信号前都已预热。该池由现有存续基金回顾性构建，缺少完整的历史 ETF 清单及退出、合并和清盘样本，仍有幸存者偏差。

## 观察与结论

1. **细分行业确实进入了投资组合。** B 有 **62/90** 次月末目标选中新增细分 ETF，其中 XSD 入选 **42** 次，XBI **22** 次。B 的日末股票仓位平均约 **75.89%**，与 A 的 **75.76%** 接近。全期波动、回撤和换手却更高，因此机会增加没有转化为更高风险调整收益。
2. **综合拓展的改善主要来自一个被实际采用的风格。** C 的七只宽基、规模及风格 ETF 中，只有 VUG 获得过正目标权重，入选 **16** 次，占全期平均净值 **6.62%**。C 的 CAGR 和夏普比 B 稍高，换手略低，回撤基本相同。其余六只未进组合，无法据此判定它们单独是否有用。
3. **证券数量增加，风险未必分散。** B 中 XLK 与 XSD 共持约 **484 天**，共持时合计占净值平均 **62.50%**，全期复权日收益相关约 **0.872**。C 中 XLK 与 VUG 共持 **292 天**，共持时平均 **70.22%**，日收益相关约 **0.959**。这些是共同持仓和收益相关性的代理，尚未穿透历史底层持仓。固定 Top 3 令最多入选比例从 **27.3% → 17.6% → 12.5%**，因此结果同时反映候选范围和排名更严格的影响。50% 上限约束单只目标，持仓会漂移，也无法限制两只相关 ETF 的合计权重。

### 历史环境检验

| 区间与指标 | A | B | C |
|---|---:|---:|---:|
| 2019–2022 夏普 | 0.732 | 0.356 | 0.334 |
| 2023 至快照结束夏普 | 0.905 | 0.334 | 0.457 |
| 2020 疫情冲击及初步反弹累计净收益 | +0.90% | −0.59% | −0.59% |
| 2022 年累计净收益 | −7.30% | −14.58% | −14.58% |
| 2023–2024 年夏普 | 0.950 | 0.472 | 0.718 |

A 在较早和较晚两个历史区间的夏普均领先。C 相对 B 的表现有变化，较早阶段稍差，较晚阶段改善。历史结果支持继续保留原 11 行业 Baseline，同时把扩展池用于研究。原池换手和相关敞口较低，但无法捕捉多数细分行业机会。扩展池提高了覆盖，固定 Top 3 下可能排挤既有行业，并加大重复风险。要判断效果能否持续，需要冻结名单和规则后使用未来新行情验证。

## 复算

> 本页的旧实验脚本、行情快照及逐日结果保存在本地研究归档。公开仓库提供现行配置的复算入口 `python backtest.py`。

```powershell
python universe.py
python -m unittest -q
```

本地快照 `data_cache/prices.csv` 的 SHA-256 为 `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`。新增快照 `data_cache/universe/new-prices.csv` 的 SHA-256 为 `d1c05e367f7829f0f357a9665937c2fc328bf1a8daf97db215cfc0ac3fe5aa2b`。同目录保存绩效、流动性、持仓、重叠诊断与净值。完整复跑五份结果逐字节一致，18 项测试通过。
