# Quanta Workbench Community · User Guide

[Product overview](../README.md) · [Download the CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE_import.csv) · [Request desktop access](../README.md#early-access)

## From a price file to a strategy comparison

**How does the length of a moving average affect trading costs and drawdown?** Start with a 10-bar moving average and a 20-bar moving average. Then try 8 and 12 bars for the fast average while keeping the slow average, dates and cost assumptions fixed.

You will import one file, run a baseline backtest, compare three settings and open a full report for a second setting. Workbench includes the strategy. Once you have the data and the desktop preview, you can run the exercise offline.

[1 Download](#1-download-the-data) · [2 Install](#2-install-and-open-workbench) · [3 Import](#3-import-the-minute-bars) · [4 Run](#4-run-the-baseline) · [5 Read the report](#5-read-the-report) · [6 Compare](#6-compare-three-settings) · [7 Run again](#7-open-a-second-report)

## 1. Download the data

Save **[rb99_SHFE_import.csv](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE_import.csv)** to your Downloads folder. The file is about 43 MB. If the browser opens a page of text, save it with the `.csv` extension. If you inspect it in a spreadsheet, close it without saving to preserve its timestamp format.

| Check | What you should see |
| --- | --- |
| Symbol and exchange | `rb99` and `SHFE` |
| Interval | One minute |
| Data rows, excluding the header | 427,664 |
| First and last timestamps | 2 Jan 2018 at 09:00 and 30 Mar 2023 at 22:59, Shanghai time |

Choose the file ending in **`_import.csv`**. The [source file and CSV reference](../examples/README.md#download-the-data) explain why the import copy omits one invalid row and how to format your own prices.

## 2. Install and open Workbench

**The desktop preview is available by invitation.** There is no public Workbench installer yet. The [Darwin and Backtest Pro downloads](../../../DOWNLOADS.md#workbench) are for other products. If you already have Workbench, skip to [Data Manager](#3-import-the-minute-bars).

1. [Request an invitation](../README.md#early-access). Include your operating system and one question you want to test.
2. Use the **Quanta Workbench Community** installer and instructions supplied with your invitation. If you receive an Ubuntu `.deb` for your machine, open it with the system software installer, check the package name and choose **Install**.
3. Launch **Quanta Workbench Community** from your applications menu. Open **Quanta → Welcome** if a previous workspace appears. This exercise requires no broker connection or data feed.
4. Select **Import Market Data** to open **Data Manager**.

![Welcome screen with Import Market Data in the lower left of the four tasks](../welcome.png)

*The screenshots in this guide show the desktop development build. Your window size and date format may differ.*

## 3. Import the minute bars

In **Data Manager**, select **View CSV** and open `rb99_SHFE_import.csv`. The Terminal previews the first 50 rows. Your database has not changed yet.

If you have used this instrument before, check **Data Inventory** first. Importing replaces existing bars with the same symbol, exchange, interval and timestamp.

Select **Import CSV → Choose CSV…** and choose the same file again. Enter these values exactly.

| Field | Value |
| --- | --- |
| Symbol | `rb99` in lowercase |
| Exchange | `SHFE` |
| Interval | `1 minute` |
| Source time zone | `Asia/Shanghai` |

Select **Import** once and wait for the confirmation.

![Import CSV dialog after a successful import of 427,664 bars, with Backtest With These Bars visible](import_complete.png)

Look for **Imported 427,664 bars**. You may also see a warning about 4,996 gaps longer than one minute. A gap can include a session break or a weekend. Compare gaps with the source and the trading calendar before treating them as missing prices.

Select **Backtest With These Bars** in the confirmation dialog. This opens **Backtest Manager** with the contract, interval and date range filled in.

## 4. Run the baseline

In **Run setup**, choose **DoubleMaStrategy** first. Selecting the strategy loads its starting parameters. A fast average reacts to recent prices sooner than a slow one. This strategy uses crossings between the two averages to change position.

![Run setup for DoubleMaStrategy with the initial 10 and 20 bar windows](run_setup.png)

| Field | First run | What to check |
| --- | --- | --- |
| Contract and interval | `rb99.SHFE` · `1 minute` | Match the imported series. |
| From and To | Keep the imported dates | In Shanghai time these are `2018-01-02` and `2023-03-30`. Other database time zones can shift the displayed dates. |
| Commission rate | `0.0001` | Enter a decimal. This means 0.01% of traded value. |
| Slippage | `1` | One price unit per fill. |
| Contract size | `10` | Multiplier used to calculate profit, loss and trading costs. |
| Price tick | `1` | Minimum price increment assumed for this test. |
| Initial capital | `1000000` | Starting account value. |

Paste this into **Strategy parameters (JSON)**. The windows count bars, so a 10-bar window uses ten one-minute observations.

```json
{"fast_window": 10, "slow_window": 20}
```

Select **Run Backtest**. Follow **Logs** in the Terminal until you see **Backtest completed**. Scroll down in **Backtest Manager** to find **Backtest report** below the form if your window is narrow.

## 5. Read the report

Check the contract and dates at the top. Expand **Run assumptions and metric definitions** to confirm the windows and costs actually used. The settings above are teaching assumptions. The source file does not document a contract roll method.

Start with **Net return**, **Ending equity**, **Max drawdown**, **Sharpe ratio** and **Simulated fills**. A fill counts one execution. A position reversal can generate two fills.

| Question | Where to look | How to read it |
| --- | --- | --- |
| When was the worst loss? | **Equity & drawdown** and **Largest drawdown** | Follow the peak, trough and recovery. An open drawdown had not recovered by the end. Workbench measures these values at daily closes, even with minute bars. |
| Did the result depend on a few months? | **Monthly returns** | Compare the strongest months with the rest of the grid. Check whether the pattern repeats across years. |
| What did a typical day look like? | **Daily return spread** | The middle line marks the median. The box covers the middle half of daily returns. |
| What did trading cost? | **P&L after costs** | Compare gross P&L with net P&L after commission and slippage. |
| Which days or executions explain a move? | **Result details**, **Daily results** and **Trades** | Use the statistics to identify a period, then inspect daily P&L and the individual fills. |

**Before running again**, record the 10/20 values in the [comparison table](#7-open-a-second-report). The next run replaces the current report. To keep the underlying rows locally, use **Download trades ↓** when fills exist, or expand **Daily results → Save CSV ↓**. Both exports contain data rows. Neither saves a complete report.

## 6. Compare three settings

Return to **Run setup**. Keep the 10/20 baseline in the form. Keep the contract, dates, costs and capital unchanged.

1. Choose **Optimize…**. In **Optimize parameters**, set **Rank by** to **Sharpe ratio**.
2. Check **Range** for `fast_window` only. Set **Start** to `8`, **End** to `12` and **Step** to `2`. Leave `slow_window` unchecked at `20`.
3. Confirm **3 parameter combinations**, then select **Run Optimization**.

![Optimize parameters dialog with one checked range from 8 to 12 in steps of 2](parameter_range.png)

The ranking table replaces the single-run report. **Find the row with `fast_window = 10` first.** That is your baseline, wherever it ranks. Compare it with 8 and 12.

| Column | How to compare the rows |
| --- | --- |
| **Sharpe ratio** | The table ranks this column from highest to lowest for this exercise. |
| **Total return** | Compare the cumulative return after costs. The single-run report calls this **Net return**. |
| **Max drawdown** | A negative percentage closer to zero indicates a shallower drawdown. |

A higher rank can come with a deeper drawdown. Check both columns before choosing a setting to inspect. All three settings used the same history. The table describes that period only.

## 7. Open a second report

The ranking table does not open a chart when you select a row. To inspect a specific setting, enter it in **Strategy parameters (JSON)** and run a single backtest. For example, try the slower 12-bar setting.

```json
{"fast_window": 12, "slow_window": 20}
```

Select **Run Backtest** again. Check the new report’s assumptions for **12** and **20**. Compare **Simulated fills**, commission and slippage with your 10/20 baseline. Use the same dates and read **P&L after costs** in each report. You can copy this table into your notes.

| Measure | 10 / 20 baseline | 12 / 20 comparison |
| --- | ---: | ---: |
| Simulated fills | | |
| Gross P&L | | |
| Commission + slippage | | |
| Net P&L | | |
| Net return | | |
| Sharpe ratio | | |
| Max drawdown | | |

Did the strategy trade less often? If net P&L improved, check whether the difference came from lower costs, higher gross P&L or both. Then use **Monthly returns** to see whether a single month drove the change.

## If you get stuck

| What you see | What to do |
| --- | --- |
| Only 50 rows are visible | **View CSV** is a preview. Use **Import CSV** to load the file. |
| An error at line 132,198 | Choose `rb99_SHFE_import.csv`. The original contains a close below its low on that line. |
| No backtest button after import | Check the import confirmation and **Logs**. If you closed the dialog, choose **Quanta → Welcome → Run a Backtest** and enter the series and dates manually. |
| A ranking table without charts | Copy the chosen parameter values into the form and select **Run Backtest**. |

[CSV reference](../examples/README.md) · [Get help](../../../SUPPORT.md#workbench-preview) · [Product overview](../README.md)
