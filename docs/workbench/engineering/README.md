<sub>[Quanta Workbench Community](../README.md) / Technical Articles</sub>

<a id="workbench-engineering"></a>

# T · Technical Articles

[Run your first backtest with sample data](../user_guide/one_fill.md) · [U · User Guides](../user_guide/README.md)

These published articles explore the assumptions behind a result. The first three topics link to the original GitHub discussions. Market Data links to two reference articles in this repository.

| Choose a topic | What you will investigate |
| --- | --- |
| [Backtesting](#backtest-notes) · 3 articles | Check the units and reconcile two days of P&L on paper. |
| [Strategy Development](#writing-a-strategy) · 4 articles | Follow one Python file from a price series to a simulated fill. |
| [Strategy Mechanics](#strategy-mechanics) · 3 articles | Isolate a change in indicator history, decision timing or order state. |
| [Market Data](#technical-reference) · 2 articles | Look up bar boundaries, observation order and the clock used for daily results. |

<a id="backtest-notes"></a>

## Backtesting

All three notes use the **same hypothetical contract**. A tick is 0.25 price units and a full point is worth 10 per contract. No installation is required.

| Article | What to check |
| --- | --- |
| [T \[Backtesting\] Tick Size, Tick Value and Contract Multiplier](https://github.com/quantatier-apps/community/discussions/21) | Distinguish the price grid from the quoted spread and convert a move into account units. |
| [T \[Backtesting\] Commission and Slippage Calculation](https://github.com/quantatier-apps/community/discussions/22) | Reconcile entry and exit costs separately. |
| [T \[Backtesting\] Partial Fills, Daily P&L and Closing Equity](https://github.com/quantatier-apps/community/discussions/23) | Follow a hypothetical split execution, an open position and the next day’s exit. |

The split in [the partial fills example](https://github.com/quantatier-apps/community/discussions/23) illustrates accounting. [The 75-bar desktop exercise](../user_guide/one_fill.md) records one fill for two contracts. You can use the accounting checks in either case.

<a id="writing-a-strategy"></a>

## Strategy Development

Read the overview and the three practical articles in sequence. Keep the **same strategy file** throughout. The worked example uses one-minute `rb99.SHFE` data on **2 January 2018** in Shanghai time. To match the historical fill, you need the same minute bars from your own source. Both examples buy two contracts. The prices, dates and clock settings differ.

| Article | Check before moving on |
| --- | --- |
| [T \[Strategy Development\] Creating and Loading a Python Strategy](https://github.com/quantatier-apps/community/discussions/24) | Start with the overview and the example strategy. Keep the entry threshold at 3. |
| [T \[Strategy Development\] Calculating Moving Averages from 30-Minute Bars](https://github.com/quantatier-apps/community/discussions/25) | Read the 09:29 and 09:59 rows. The first average is 3813.17235. |
| [T \[Strategy Development\] Backtesting a Multi-Timeframe Entry Strategy](https://github.com/quantatier-apps/community/discussions/26) | Explain why 23 decision points lead to six comparisons and one order. |
| [T \[Strategy Development\] Verifying Simulated Fills and Net P&L](https://github.com/quantatier-apps/community/discussions/27) | Reconcile the 13:30 fill. Save the baseline before changing the threshold. |

Check the [data source](../data/README.md#data-source) and [Time Zones and Trading Day Boundaries](../technical_reference/time_zones_and_trading_days.md) before reproducing the figures. For a separate cost experiment, see [Hold the rule fixed and change slippage](../user_guide/first_backtest.md#6-change-one-assumption).

<a id="strategy-research"></a>

## Strategy Mechanics

Each experiment stands on its own. For the full strategy, see [Strategy Development](#writing-a-strategy).

| Experiment | What changes? |
| --- | --- |
| [T \[Strategy Mechanics\] Moving Average Direction and Historical Data Requirements](https://github.com/quantatier-apps/community/discussions/28) | One extra close makes a comparison possible. |
| [T \[Strategy Mechanics\] Input Bar Intervals and Strategy Callback Timing](https://github.com/quantatier-apps/community/discussions/29) | Supplying hours directly changes where the strategy receives them. |
| [T \[Strategy Mechanics\] Managing Pending Orders and Preventing Duplicate Entries](https://github.com/quantatier-apps/community/discussions/30) | A pending order changes potential exposure while the position stays flat. |

<a id="technical-reference"></a>

## Market Data

[Browse the reference by question](../technical_reference/README.md) or reproduce a calculation directly.

- [T \[Market Data\] Bar Aggregation and Time Boundaries](../technical_reference/bar_construction.md) traces the input rows behind each completed bar in Community 0.1.11.
- [T \[Market Data\] Time Zones and Trading Day Boundaries](../technical_reference/time_zones_and_trading_days.md) follows two sessions across midnight.

---

[Engineering discussions](https://github.com/quantatier-apps/community/discussions/categories/engineering) · [Workbench home](../README.md) · [U · User Guides](../user_guide/README.md)
