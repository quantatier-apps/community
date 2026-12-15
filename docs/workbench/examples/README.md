# One-minute market data · CSV reference

[Workbench overview](../README.md) · **[Open the User Guide](../user_guide/README.md)** · [Request desktop access](../README.md#early-access)

Use this page to download the data, check its source and prepare your own CSV. The [User Guide](../user_guide/README.md) walks through setup, import, backtesting, parameter comparison and charts.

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

Follow the [Data Manager walkthrough](../user_guide/README.md#3-import-the-minute-bars). Use `rb99`, `SHFE`, `1 minute` and `Asia/Shanghai` for the import file.

## Run the backtest

[Use the illustrated run settings](../user_guide/README.md#4-run-the-baseline), then [read the charts](../user_guide/README.md#5-read-the-report) and [compare parameter combinations](../user_guide/README.md#6-compare-three-settings).

[Workbench overview](../README.md) · [Ask for help](../../../SUPPORT.md#workbench-preview)
