<sub>[← Quanta Workbench Community](../README.md)</sub>

# Historical Market Data

For your first run, use [75 synthetic bars](demo01_SHFE_1m.csv) and the [complete strategy in U01A](../user_guide/one_fill.md#prepare-the-example). No historical prices or data subscription are needed.

For a chart with a decline and recovery, save [375 invented minute bars](demo05_SHFE_1m.csv) and use [U06A · The five-day example](../user_guide/backtests/run_range.md#five-days). Use `demo05.SHFE` for 12–16 January 2026. Each day has 75 rows. Both practice files use fictional prices and the database clock.

Already have your own file? [Check the required columns](#read-the-csv-format), then [import it and verify the bars](../user_guide/data_to_bars.md).

## Download the data

For US stock examples, [choose free daily or one-minute data](../user_guide/provider_setup.md). Prepare a CSV outside Workbench. Record the symbol, exchange, interval and source time zone. Both practice files above contain fictional prices.

## Import the CSV

In **Data Manager**, choose **Import CSV** and select your file. Enter the symbol, exchange and source time zone from your export. Match the interval to the file. Both practice files use `1 minute`.

[U01B · Preview and import your CSV →](../user_guide/data_to_bars.md#2-preview-then-import)

## Run the backtest

Choose **Backtest With These Bars** in the confirmation dialog. Workbench fills in the instrument, interval and date range. Check the strategy and costs, then choose **Run Backtest**. Wait for **Backtest completed** in **Logs** and verify the report’s contract and dates.

[U01A · Run one day](../user_guide/one_fill.md#run-the-baseline) · [U06A · Run five days](../user_guide/backtests/run_range.md#five-days) · [U01C · Read the historical case](../user_guide/first_backtest.md)

## Read the CSV format

Save one instrument, exchange and interval per file. Use UTF-8, separate fields with commas and sort rows by timestamp, earliest first. Each timestamp should appear only once.

| Column | What to enter |
| --- | --- |
| `datetime` | Date and time in the source time zone, using `YYYY-MM-DD HH:MM:SS`. |
| `open`, `high`, `low`, `close` | Prices for each bar. Both open and close must fall within the low–high range. |
| `volume` | A nonnegative number. |
| `turnover`, `open_interest` | Optional. Workbench stores zero for omitted columns. |
| `symbol`, `exchange` | Optional. If present, match the import form exactly, including case. |

### CSV header

```csv
symbol,exchange,datetime,open,high,low,close,volume,turnover,open_interest
```

For a blank file, choose **Download CSV Template** in the import dialog.

## Data source

The historical example in the guide used data from the June 2023 vn.py Gplearn course materials. The supplied label is `rb99`. The file does not specify how contracts were combined or rolled.

The source row for **6 August 2019 at 09:01 Shanghai time** reports a close of 3652.9742 below the low of 3653.3159. Workbench rejects bars with prices outside their recorded range.

The example used the remaining 427,664 bars. No replacement price was inserted.

---

[Get help with a CSV import](../../../SUPPORT.md#workbench-preview)

[U02B · Find stored bars](../user_guide/answers/find_my_bars.md) · [T02 · Writing a Strategy](../engineering/README.md#writing-a-strategy) · [T04B · Time zones](../technical_reference/time_zones_and_trading_days.md)
