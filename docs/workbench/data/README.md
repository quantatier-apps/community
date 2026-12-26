<sub>[← Quanta Workbench Community](../README.md)</sub>

# Historical Market Data

## Download the data

1. In your market data provider’s portal, choose one instrument and a date range you can access. Select **1 minute** and export the bars as CSV.
2. Note the symbol, exchange and time zone used for the timestamps. Check the [required columns](#read-the-csv-format) before importing.

This repository does not distribute market data.

## Import the CSV

In **Data Manager**, choose **Import CSV** and select your file. Enter the symbol, exchange and source time zone from your export. Set the interval to `1 minute`.

[See the import steps and confirmation screen →](../user_guide/README.md#3-import-the-minute-bars)

## Run the backtest

Choose **Backtest With These Bars** in the confirmation dialog. Workbench fills in the instrument, interval and date range.

[Continue with the first backtest in the User Guide →](../user_guide/README.md#4-run-the-baseline)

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
