# Import one-minute prices and run a backtest

[Quanta Workbench Community](../README.md) · [Download the CSV for import](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE_import.csv) · [Request desktop access](../README.md#early-access)

Use the same file to learn the CSV format and run a strategy on your own computer. You can inspect the data without Workbench. To run the backtest, you need the desktop preview. You can work offline without a broker connection.

## Download the data

**Use [rb99_SHFE_import.csv](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE_import.csv) for the walkthrough.** It contains 427,664 one-minute bars for `rb99.SHFE` from 2 January 2018 through 30 March 2023. The download is about 43 MB. If your browser shows text, save the file with the `.csv` extension.

<details>
<summary>Original file and the one excluded row</summary>

[Download the original rb99_SHFE.csv](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE.csv) for reference. It contains 427,665 data rows. The source file comes from the June 2023 vn.py Gplearn course materials. We use the supplied series label `rb99`. The file does not specify how contracts were combined or rolled.

Workbench rejects the original file at line 132,198, counting the header. At `2019-08-06 09:01:00`, the close of `3652.9742` falls below the low of `3653.3159`. The import copy omits that single row. Every other row is unchanged. We did not estimate a replacement price or fill in the missing minute.

[SHA-256 checksums for both files](../SHA256SUMS)

</details>

## Read the CSV format

The header and first data row look like this.

```csv
symbol,exchange,datetime,open,high,low,close,volume,turnover,open_interest
rb99,SHFE,2018-01-02 09:00:00,3789.7143,3797.8226,3785.4944,3788.1972,81382.0,3090731500.0,2922040.0
```

| Columns | What to put in your own file |
| --- | --- |
| `datetime` | Required. Use `YYYY-MM-DD HH:MM:SS` in the source time zone. |
| `open`, `high`, `low`, `close` | Required. Open and close must fall within the low–high range. |
| `volume` | Required. Use a nonnegative number. |
| `turnover`, `open_interest` | Optional. Omitted columns are stored as zero. |
| `symbol`, `exchange` | Optional in the file. If present, match the import form exactly, including case. |

Save a comma-separated UTF-8 file with one instrument, exchange and interval per file. Keep timestamps unique and in ascending order. You can also choose **Download CSV Template** in the import dialog.

## Import the CSV

1. On the Welcome screen, open **Import Market Data**. In **Data Manager**, choose **View CSV** to inspect the header and first 50 rows.
2. Choose **Import CSV → Choose CSV…** and select `rb99_SHFE_import.csv`.
3. Use these settings for this file. For your own CSV, use the time zone in which its timestamps were recorded.

   | Field | Value |
   | --- | --- |
   | Symbol | `rb99` (lowercase) |
   | Exchange | `SHFE` |
   | Interval | `1 minute` |
   | Source time zone | `Asia/Shanghai` |

4. Check whether you already have this series in **Data Inventory**. Importing replaces matching bars. Choose **Import** and check that the import count is **427,664**.
5. Select **Backtest With These Bars**. Workbench carries the instrument, interval and date range into the backtest.

The first timestamp is `2018-01-02 09:00:00` and the last is `2023-03-30 22:59:00` in the source time zone. Local display times can differ. A gap warning counts intervals longer than a minute, including breaks between sessions. Check the trading calendar and source coverage before deciding that a bar is missing.

## Run the backtest

In **Run setup**, select **DoubleMaStrategy**. Use the following example settings for a first run. The costs and contract settings are assumptions for the exercise.

| Field | Value |
| --- | --- |
| Contract | `rb99.SHFE` |
| Interval | `1 minute` |
| From / To | `2018-01-02` / `2023-03-30` |
| Commission rate | `0.0001` (0.01%) |
| Slippage | `1` |
| Contract size | `10` |
| Price tick | `1` |
| Initial capital | `1000000` |
| Strategy parameters (JSON) | `{"fast_window":10,"slow_window":20}` |

Select **Run Backtest**. When the run finishes, review the equity curve and drawdown in your local report. Choose **Trades** to inspect individual simulated executions. To explore how transaction costs affect this strategy, change only **Slippage**, run it again and compare the two reports.

[Workbench overview](../README.md) · [Ask for help](../../../SUPPORT.md#workbench-preview)
