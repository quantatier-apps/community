<sub>[Workbench Documentation](../README.md) / [Reports](../README.md#reading-reports)</sub>

# U [Reports] Export Trades and Daily Results and Record Backtest Settings

Save your results while the completed run is still on screen. The next completed run replaces the report. In Community 0.1.12, the two CSV files let you inspect the numbers in a spreadsheet. Backtest Manager has no command to reopen those files as an interactive report.

## Capture the completed run

Check **Logs** for **Backtest completed** for the run you want to save. In **Backtest Manager**, scroll below the form to **Backtest report**. The form can already show another test. Confirm the strategy, contract, dates and costs in the report’s **Run assumptions and metric definitions**.

Keep a short note alongside the exports. Record the strategy class and its parameter values, contract, interval, requested dates, initial capital, multiplier, tick size, commission rate and slippage. Include the data source and time zone. Keep a copy of the strategy you ran, especially if the entry rule is written directly in the file.

## Save each table separately

Choose an empty folder so you can keep both suggested filenames without overwriting an earlier result.

| Action | Suggested filename | Contents |
| --- | --- | --- |
| Select **Download trades ↓** in the report header when fills exist | `quanta_backtest_trades.csv` | One row per simulated execution |
| Expand **Daily results** and select **Save CSV ↓** | `quanta_daily_results.csv` | Closing prices, positions, costs, P&L and equity by day |

Scroll down after expanding **Daily results** if the rows are below the window. Scroll right for **Net P&L**. The table’s **Closing position** is a quantity. The daily file gives you the price in `close_price`.

Confirm each save in its dialog. With zero fills the trade download is hidden. Save the daily table and record the zero count. The CSVs contain data rows and column headings. Save a screenshot separately if you need the chart as displayed.

## Check the files before leaving

Count the trade rows below the header and compare the count with **Simulated fills**. Compare the last daily `balance` with **Ending equity**, allowing for display rounding.

| Folder | Input | Trade rows | Daily rows | Final balance |
| --- | --- | ---: | ---: | ---: |
| `slippage_1` | [first backtest baseline](../one_fill.md#run-the-baseline) | 1 | 1 | 999,939.786 |
| `slippage_2` | [First backtest](../one_fill.md#keep-the-evidence-and-change-one-number) with slippage of 2 | 1 | 1 | 999,919.786 |
| `four_days` | [Five-day sample through Thursday](../backtests/run_range.md#set-a-narrower-range) | 1 | 4 | 999,999.786 |
| `five_days` | [Five-day sample through Friday](../backtests/run_range.md#five-days) | 1 | 5 | 1,000,159.786 |

The first two runs have identical trade rows. Check the slippage column in the daily file to tell them apart.

[Keep a research record](../research/run_record.md) includes a blank form for the assumptions behind the two tables.

---

**Next → [Match the one-day fill to the closing position](reconcile_fill.md)**

Using the five-day example? [Check net return and maximum drawdown](read_metrics.md).

[All chapters](../README.md#all-chapters) · [Reports](../README.md#reading-reports) · [Start here](../README.md)
