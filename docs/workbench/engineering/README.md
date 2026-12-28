<sub>[Quanta Workbench Community](../README.md) / Technical Articles</sub>

<a id="workbench-engineering"></a>

# T · Technical Articles

[New to Workbench? Run your first backtest with U01A](../user_guide/one_fill.md) · [Browse the U series](../user_guide/README.md)

These published articles explore the assumptions behind a result. T01–T03 open the original GitHub discussions. T04 opens the two reference articles in this repository. The T codes are labels in this index.

| Choose a series | What you will investigate |
| --- | --- |
| [T01 · Backtest Notes](#backtest-notes) · 3 articles | Check the units and reconcile two days of P&L on paper. |
| [T02 · Writing a Strategy](#writing-a-strategy) · 4 articles | Follow one Python file from a price series to a simulated fill. |
| [T03 · Strategy Research](#strategy-research) · 3 articles | Isolate a change in indicator history, decision timing or order state. |
| [T04 · Technical Reference](#technical-reference) · 2 articles | Look up bar boundaries, observation order and the clock used for daily results. |

<a id="backtest-notes"></a>

## T01 · Backtest Notes

All three notes use the **same hypothetical contract**. A tick is 0.25 price units and a full point is worth 10 per contract. No installation is required.

| Article | What to check |
| --- | --- |
| [T01A · What is one tick worth? Tick size, spread and contract multiplier](https://github.com/quantatier-apps/community/discussions/21) | Distinguish the price grid from the quoted spread and convert a move into account units. |
| [T01B · Two ticks of slippage and a 0.01% commission. What does the trade cost?](https://github.com/quantatier-apps/community/discussions/22) | Reconcile entry and exit costs separately. |
| [T01C · One order, two fills. How do you reconcile P&L and closing equity?](https://github.com/quantatier-apps/community/discussions/23) | Follow a hypothetical split execution, an open position and the next day’s exit. |

The split in T01C illustrates accounting. [U01A · The 75-bar desktop exercise](../user_guide/one_fill.md) records one fill for two contracts. You can use the accounting checks in either case.

<a id="writing-a-strategy"></a>

## T02 · Writing a Strategy

Read the overview and the three practical articles in sequence. Keep the **same strategy file** throughout. The worked example uses one-minute `rb99.SHFE` data on **2 January 2018** in Shanghai time. To match the historical fill, you need the same minute bars from your own source. Both examples buy two contracts. The prices, dates and clock settings differ.

| Article | Check before moving on |
| --- | --- |
| [T02A · Start Here](https://github.com/quantatier-apps/community/discussions/24) | Start with the overview and the example strategy. Keep the entry threshold at 3. |
| [T02B · Calculate a Moving Average from 30-Minute Bars](https://github.com/quantatier-apps/community/discussions/25) | Read the 09:29 and 09:59 rows. The first average is 3813.17235. |
| [T02C · Backtest a 15-Minute Entry Rule](https://github.com/quantatier-apps/community/discussions/26) | Explain why 23 decision points lead to six comparisons and one order. |
| [T02D · Verify Simulated Fills and Net P&L](https://github.com/quantatier-apps/community/discussions/27) | Reconcile the 13:30 fill. Save the baseline before changing the threshold. |

Check the [data source](../data/README.md#data-source) and [T04B · Time Zones and Trading Days](../technical_reference/time_zones_and_trading_days.md) before reproducing the figures. For a separate cost experiment, see [U01C · Hold the rule fixed and change slippage](../user_guide/first_backtest.md#6-change-one-assumption).

<a id="strategy-research"></a>

## T03 · Strategy Research

Each experiment stands on its own. For the full strategy, see [T02 · Writing a Strategy](#writing-a-strategy).

| Experiment | What changes? |
| --- | --- |
| [T03A · The moving average is 102. Is it rising?](https://github.com/quantatier-apps/community/discussions/28) | One extra close makes a comparison possible. |
| [T03B · Same hourly closes, different callback counts](https://github.com/quantatier-apps/community/discussions/29) | Supplying hours directly changes where the strategy receives them. |
| [T03C · How did a flat strategy buy twice?](https://github.com/quantatier-apps/community/discussions/30) | A pending order changes potential exposure while the position stays flat. |

<a id="technical-reference"></a>

## T04 · Technical Reference

[Browse the reference by question](../technical_reference/README.md) or reproduce a calculation directly.

- [T04A · Bar Construction](../technical_reference/bar_construction.md) traces the input rows behind each completed bar in Community 0.1.11.
- [T04B · Time Zones and Trading Days](../technical_reference/time_zones_and_trading_days.md) follows two sessions across midnight.

---

[Engineering discussions](https://github.com/quantatier-apps/community/discussions/categories/engineering) · [Workbench home](../README.md) · [U · User Guides](../user_guide/README.md)
