<sub>[← Quanta Workbench Community](../README.md)</sub>

# User Guide

How does the length of a moving average affect trading costs and drawdown?

Test the built-in strategy with fast averages of 8, 10 and 12 bars. Keep the slow average at 20 bars. You can run all three tests offline with the desktop preview and the sample CSV.

**US stock data · Setup previews**

[Massive — five daily bars](massive.md) · [Alpaca — one-minute bars from IEX](alpaca.md)

Both guides use **Bring Your Own Key (BYOK)**. You get a key from the provider and Workbench downloads the bars directly to your computer. Community 0.1.12 does not include either connector. The [CSV walkthrough](#1-download-the-data) needs no key.

<details>
<summary>Jump to a step</summary>

1. [Download the data](#1-download-the-data)
2. [Install and open Workbench](#2-install-and-open-workbench)
3. [Import the minute bars](#3-import-the-minute-bars)
4. [Run the baseline](#4-run-the-baseline)
5. [Read the report](#5-read-the-report)
6. [Compare three settings](#6-compare-three-settings)
7. [Open a second report](#7-open-a-second-report)

</details>

## 1. Download the data

**[Download the one-minute CSV ↓](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/data/rb99_SHFE_import.csv)**

Save `rb99_SHFE_import.csv` in your Downloads folder. The file contains 427,664 one-minute bars for rb99.SHFE and is about 43 MB.

<details>
<summary>Check the file before importing</summary>

The first row is 2 Jan 2018 at 09:00 and the last is 30 Mar 2023 at 22:59, both in Shanghai time. The row count excludes the header.

If your browser opens a page of text, save the file with the `.csv` extension. If you inspect the data in a spreadsheet, close it without saving to preserve the timestamp format.

[CSV format and data source](../data/README.md#read-the-csv-format)

</details>

## 2. Install and open Workbench

The desktop preview is available by invitation. There is no public installer yet.

1. [Request an invitation](../README.md#early-access) with your operating system and a question you want to test.
2. Follow the installation instructions in your invitation. If you receive an Ubuntu `.deb` package, open it with the system software installer, check the package name and choose **Install**.
3. Launch **Quanta Workbench Community** from your applications menu. If a previous workspace opens, choose **Quanta → Welcome**.
4. Select **Import Market Data** to open **Data Manager**. You can leave the broker and data feed settings blank.

![Welcome screen with Import Market Data in the lower left of the four tasks](../welcome.png)

<sub>These screenshots show the desktop development build. Window sizes and date formats may vary.</sub>

## 3. Import the minute bars

In **Data Manager**, select **View CSV** and open `rb99_SHFE_import.csv`. The Terminal previews the first 50 rows. Your database has not changed yet.

> **Before importing**
>
> Check **Data Inventory** if you have used this instrument before. Importing replaces bars with the same symbol, exchange, interval and timestamp.

Select **Import CSV → Choose CSV…** and choose the same file again. Enter these values exactly.

| Field | Value |
| --- | --- |
| Symbol | `rb99` in lowercase |
| Exchange | `SHFE` |
| Interval | `1 minute` |
| Source time zone | `Asia/Shanghai` |

Select **Import** once and wait for the confirmation.

![Import CSV dialog after a successful import of 427,664 bars, with Backtest With These Bars visible](import_complete.png)

Look for **Imported 427,664 bars**.

<details>
<summary>What if Workbench reports 4,996 gaps?</summary>

The gap check flags intervals longer than one minute. A gap can include a session break or a weekend. Compare gaps with the source and the trading calendar before treating them as missing prices.

</details>

Select **Backtest With These Bars** in the confirmation dialog. This opens **Backtest Manager** with the contract, interval and date range filled in.

## 4. Run the baseline

In **Run setup**, choose **DoubleMaStrategy** first. Selecting the strategy loads its starting parameters. A fast average reacts to recent prices sooner than a slow one. This strategy uses crossings between the two averages to change position.

![Run setup for DoubleMaStrategy with the initial 10 and 20 bar windows](run_setup.png)

| Field | First run | What to check |
| --- | --- | --- |
| Contract and interval | `rb99.SHFE` at `1 minute` | Match the imported series. |
| From and To | Keep the imported dates | In Shanghai time these are `2018-01-02` and `2023-03-30`. Other database time zones can shift the displayed dates. |
| Commission rate | `0.0001` | Enter a decimal. This means 0.01% of traded value. |
| Slippage | `1` | One price unit per fill. |
| Contract size | `10` | Multiplier used to calculate profit, loss and trading costs. |
| Price tick | `1` | Minimum price increment assumed for this test. |
| Initial capital | `1000000` | Starting account value. |

### Strategy parameters

Paste the following values into **Strategy parameters (JSON)**. A 10-bar window uses ten one-minute observations.

```json
{"fast_window": 10, "slow_window": 20}
```

Select **Run Backtest**. Follow **Logs** in the Terminal until you see **Backtest completed**. Scroll down in **Backtest Manager** to find **Backtest report** below the form if your window is narrow.

## 5. Read the report

Check the contract and dates at the top. Expand **Run assumptions and metric definitions** to confirm the windows and costs actually used. The settings above are teaching assumptions. The source file does not document a contract roll method.

Read the headline figures in three groups.

- Check **Net return** and **Ending equity** to see how the account changed.
- Read **Max drawdown** alongside the **Sharpe ratio** to assess risk.
- Check **Simulated fills** for trading activity. Each fill counts one execution. A reversal can generate two fills.

### Charts and trade details

| Question | Where to look | How to read it |
| --- | --- | --- |
| When was the worst loss? | **Equity & drawdown** and **Largest drawdown** | Follow the peak, trough and recovery. An open drawdown had not recovered by the end. Workbench measures these values at daily closes, even with minute bars. |
| Did the result depend on a few months? | **Monthly returns** | Compare the strongest months with the rest of the grid. Check whether the pattern repeats across years. |
| What did a typical day look like? | **Daily return spread** | The middle line marks the median. The box covers the middle half of daily returns. |
| What did trading cost? | **P&L after costs** | Compare gross P&L with net P&L after commission and slippage. |
| Which days or executions explain a move? | **Result details**, **Daily results** and **Trades** | Use the statistics to identify a period, then inspect daily P&L and the individual fills. |

> **Save your baseline before the next run**
>
> The next run replaces the report. Record the 10/20 values in the [comparison table](#comparison-table) first.

To keep the underlying data on your computer, use **Download trades ↓** when fills exist or expand **Daily results → Save CSV ↓**. Both export data rows only.

## 6. Compare three settings

Return to **Run setup** with the 10/20 baseline in the form. Leave the contract, dates, costs and capital unchanged.

1. Choose **Optimize…**. In **Optimize parameters**, set **Rank by** to **Sharpe ratio**.
2. Check **Range** for `fast_window` only. Set **Start** to `8`, **End** to `12` and **Step** to `2`. Leave `slow_window` unchecked at `20`.
3. Confirm **3 parameter combinations**, then select **Run Optimization**.

![Optimize parameters dialog with one checked range from 8 to 12 in steps of 2](parameter_range.png)

### Read the ranking table

Find the row with `fast_window = 10`. That is your baseline, wherever it ranks. Compare it with 8 and 12.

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

Select **Run Backtest** again. Check the new report’s assumptions for **12** and **20**. Compare **Simulated fills**, commission and slippage with your 10/20 baseline. Use the same dates and read **P&L after costs** in each report.

### Comparison table

Copy this table into your notes and enter the values from each report.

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
| Import fails at line 132,198 with an older download | [Download the current CSV](../data/README.md#download-the-data). It excludes the row with a close below the recorded low. |
| No backtest button after import | Check the import confirmation and **Logs**. If you closed the dialog, choose **Quanta → Welcome → Run a Backtest** and enter the series and dates manually. |
| A ranking table without charts | Copy the chosen parameter values into the form and select **Run Backtest**. |

If the problem persists, [get help with Workbench](../../../SUPPORT.md#workbench-preview). Include the step number and any error message.

---

[← Back to the product overview](../README.md)
