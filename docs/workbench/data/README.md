<sub>[← Quanta Workbench Community](../README.md)</sub>

# Historical Market Data

Use the sample for your first backtest. If you have your own prices, [check the required columns](#read-the-csv-format) before importing.

## Download the data

**[Download the one-minute CSV ↓](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/data/rb99_SHFE_import.csv)**

| File | rb99_SHFE_import.csv |
| --- | --- |
| Instrument | rb99.SHFE |
| Period | 2 Jan 2018 to 30 Mar 2023 |
| Coverage | 427,664 one-minute bars |
| Size | About 43 MB |

Save the file as `rb99_SHFE_import.csv`. It is ready to import into Workbench.

## Import the CSV

In **Data Manager**, choose **Import CSV** and select the downloaded file. Set the symbol to `rb99`, exchange to `SHFE`, interval to `1 minute` and source time zone to `Asia/Shanghai`.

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

### Example row

```csv
symbol,exchange,datetime,open,high,low,close,volume,turnover,open_interest
rb99,SHFE,2018-01-02 09:00:00,3789.7143,3797.8226,3785.4944,3788.1972,81382.0,3090731500.0,2922040.0
```

For a blank file, choose **Download CSV Template** in the import dialog.

## Data source

The series comes from the June 2023 vn.py Gplearn course materials. The supplied label is `rb99`. The file does not specify how contracts were combined or rolled.

The source row for **6 August 2019 at 09:01 Shanghai time** reports a close of 3652.9742 below the low of 3653.3159. Workbench rejects bars with prices outside their recorded range.

The download omits that single row. All 427,664 remaining bars are unchanged. No replacement price was inserted.

[Verify the CSV with its SHA-256 checksum](../SHA256SUMS)

---

[Get help with a CSV import](../../../SUPPORT.md#workbench-preview)
