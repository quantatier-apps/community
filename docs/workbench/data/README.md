<sub>[Home](../../../README.md) / [Workbench](../README.md) / [User Guides](../user_guide/README.md)</sub>

# Historical Market Data

## Choose a practice file

All three files contain synthetic one-minute bars. Use the [practice strategy for your first backtest](../user_guide/one_fill.md#prepare-the-example) without a broker or data subscription. Open a CSV on GitHub and choose **Download raw file**.

| What to try | CSV | Contract | Dates | Bars |
| --- | --- | --- | --- | ---: |
| [Trace a single fill](../user_guide/one_fill.md) | [demo01_LOCAL_1m.csv](demo01_LOCAL_1m.csv) | `demo01.LOCAL` | 9 Jan 2026 | 75 |
| [Find a drawdown and recovery](../user_guide/backtests/run_range.md#five-days) | [demo05_LOCAL_1m.csv](demo05_LOCAL_1m.csv) | `demo05.LOCAL` | 12–16 Jan 2026 | 375 |
| [Check a long run](../user_guide/backtests/run_range.md#long-run) | [demo99_LOCAL_1m.csv](demo99_LOCAL_1m.csv) (26.2 MB) | `demo99.LOCAL` | 3 Jan 2022 – 31 Oct 2025 | 400,000 |

The two shorter exercises use 75 minutes per day. The long exercise uses 400 minutes on every weekday for 1,000 sessions. Its prices and volumes were generated from scratch. The dates follow a fictional schedule with no exchange holidays. Use these files to check your workflow. They provide no evidence about performance in a real market.

**Used an earlier guide?** The new files use `LOCAL`. If your existing practice series has a different exchange, download the new CSV and import it under `LOCAL` to follow these instructions. You can keep your old series. Check the full contract name in **Run setup**.

Already have your own file? [Check the required columns](#read-the-csv-format), then [import it and verify the bars](../user_guide/data_to_bars.md).

## Download the data

For US stock examples, [choose free daily or one-minute data](../user_guide/provider_setup.md). Prepare a CSV outside Workbench. Record the symbol, exchange, interval and source time zone. See [Where to use your API keys](../user_guide/datafeed_settings.md).

## Import the CSV

Open **Data Manager → View CSV** to preview the file. Check **Data Inventory** before importing. For the same symbol, exchange and interval, an import replaces bars with matching timestamps.

Choose **Import CSV → Choose CSV…** and select the file again.

- **Practice files** · Enter just the symbol (`demo01`, `demo05` or `demo99`). Choose **LOCAL** and **1 minute**. Set **Source time zone** to the **Data time zone** shown in Data Manager so the times match the exercise.
- **Your own prices** · Use the symbol, exchange, interval and **Source time zone** of your file.

Choose **Import**. To check the result, select your instrument in **Data Inventory**, set the dates in **Historical Bars** and choose **View Bars**. Compare one close and volume with the same bar in your CSV.

[Import settings](../user_guide/data_to_bars.md#2-preview-then-import) · [Find your data after reopening](../user_guide/setup/workspace_files.md)

## Run the backtest

Choose **Quanta → Welcome → Run a Backtest**. Enter the instrument, interval and dates you just checked. If the import confirmation is still open, **Backtest With These Bars** fills in those fields for you.

Check the strategy and costs, then choose **Run Backtest**. Wait for **Backtest completed** in **Logs** and verify the report’s contract and dates.

[Run one day](../user_guide/one_fill.md#run-the-baseline) · [Run five days](../user_guide/backtests/run_range.md#five-days) · [Run 1,000 sessions](../user_guide/backtests/run_range.md#long-run) · [Read the historical case](../user_guide/first_backtest.md)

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

[Find stored bars](../user_guide/answers/find_my_bars.md) · [Strategy Development](../engineering/README.md#writing-a-strategy) · [Time zones](../technical_reference/time_zones_and_trading_days.md)
