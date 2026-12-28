<sub>[Workbench Documentation](../README.md) / [U08 · Charts & Visualization](../README.md#charts-and-visualization)</sub>

# U08A · Trace a drop in equity to a day with no fills

The simulated account loses 160 on Wednesday. The trade list has no Wednesday entry. Use the chart to find the day, then check which position caused the loss.

Start with [U06A · Run the five-day example](../backtests/run_range.md#five-days). Check that the report covers **demo05.LOCAL** from 12 to 16 January 2026. If you ran the shorter comparison, restore **To** to 16 January and choose **Run Backtest**. The 75-minute exercise gives only one daily close.

![The five-day report shows a drop on 14 January and a new high on 16 January](five_days.svg)

## Find the date

1. In **Backtest report**, find **Equity & drawdown**. The upper line shows closing equity. The dashed line marks the initial capital of 1,000,000.
2. Find the red marker in the upper chart. Read the trough date in **Largest drawdown**. For this run it falls on **14 January**.
3. Expand **Daily results** and find that date. Scroll across the table to compare these columns.

| Fills | Opening position | Closing position | Trading P&L | Holding P&L | Net P&L |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | 2 | 0 | −160 | −160 |

## Check the move against the prices

Choose **Save CSV ↓** under **Daily results**. In the exported rows for 13 and 14 January, compare `close_price` and `balance`.

| Date | Closing price | Closing equity |
| --- | ---: | ---: |
| 13 Jan | 114 | 1,000,119.786 |
| 14 Jan | 106 | 999,959.786 |

The two contracts carried over from Tuesday. The price fell eight points, worth 10 each per contract. That gives **(106 − 114) × 2 × 10 = −160**. The change in balance matches the holding loss.

On your own chart, start with the same two rows. If Wednesday also had fills, check **Trading P&L**, commission and slippage before attributing the whole move to the overnight position.

---

**Next → [Follow the recovery](drawdown_path.md)**

[All chapters](../README.md#all-chapters) · [U08 · Charts & Visualization](../README.md#charts-and-visualization) · [Start here](../README.md)

Related guides · [U07B · Check the figures](../reports/read_metrics.md)
