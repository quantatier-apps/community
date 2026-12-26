<sub>[Workbench Documentation](../README.md) / [U08 · Charts & Visualization](../README.md#charts-and-visualization)</sub>

# U08B · Check whether a drawdown has recovered

Thursday earns 40. Has the account recovered? Compare two reports that differ by one day. You can verify the answer from the daily rows even if the equity curve looks nearly flat.

Use [U06A · Run the five-day example](../backtests/run_range.md#five-days) with the original strategy and costs. If you have the full run open, [save both tables](../reports/save_report.md) before changing the dates. If both runs are already saved, compare their daily rows with the two charts below.

## End the test on Thursday

Set **From** to 12 January 2026 and **To** to 15 January 2026. Select **Run Backtest**. Under **Equity & drawdown**, find the deepest point of the lower curve. Read **Largest drawdown** and note the peak on Tuesday, the trough on Wednesday and the open status at the end.

![Four daily closes through 15 January, with the lower curve still below zero](four_days.svg)

Expand **Daily results**. Thursday's positive **Net P&L** recovers only 40 of Wednesday's 160 loss. Save the two exports in `four_days`. Check the remaining gap in the daily `drawdown` column.

<a id="add-friday-and-check-the-first-close-back-at-the-peak"></a>

## Add Friday and find the first close at or above the previous peak

Change only **To** to 16 January. Choose **Run Backtest** again. Save both exports in a separate `five_days` folder. Compare the first four dates in both daily files before looking at Friday.

| Date in January | Net P&L | Closing equity | Drawdown (account units) |
| --- | ---: | ---: | ---: |
| Tue 13 | +80 | 1,000,119.786 | 0 |
| Wed 14 | −160 | 999,959.786 | −160 |
| Thu 15 | +40 | 999,999.786 | −120 |
| Fri 16 | +160 | 1,000,159.786 | 0 |

![The same test through Friday, with the lower curve returning to zero](five_days.svg)

The table shows the last four dates of the five-day run in account units. The lower chart shows percentages. On Friday that curve reaches zero and the green marker on the equity curve identifies the recovery. **Largest drawdown** now has a recovery date. The peak and trough dates for this decline stay the same.

Friday closed 40 above Tuesday's peak. The daily chart establishes which close recovered the loss. To investigate the time within that session, you need finer observations.

---

**Next → [Have a second reader check the five-day result](../research/research_review.md)**

[All chapters](../README.md#all-chapters) · [U08 · Charts & Visualization](../README.md#charts-and-visualization) · [Start here](../README.md)

Related guides · [U08A · Trace a drop in equity](equity_curve.md) · [U08C · Plot a one-day fill in a spreadsheet](price_context.md)
