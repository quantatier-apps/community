<sub>[Home](../../../README.md) / [Workbench](../README.md) / User Guides</sub>

<a id="user-guide"></a>
<a id="workbench-documentation"></a>

# U · User Guides

Community 0.1.12 · Ubuntu desktop preview · [Request access](../../../GETTING_STARTED.md#early-access) · [Getting started](../../../GETTING_STARTED.md)

[First backtest](#start-here) · [All chapters](#all-chapters) · [Find a task](#choose-your-next-task) · [Troubleshooting](#workbench-answers)

## Start here

Follow a single simulated trade from a CSV file to the daily result. The example includes the strategy and 75 fictional prices. You won’t need a market data account or any Python experience.

1. [Install Community and open your workspace](setup/install_community.md). Have the `.deb` file? [Go straight to the Terminal steps](setup/install_community.md#install-the-deb-in-terminal).
2. [Run your first backtest](one_fill.md). Find one buy of two contracts at 107.
3. [Check the two exported tables](reports/save_report.md). Keep the two runs in separate folders.
4. [Match the fill to the closing position](reports/reconcile_fill.md). Explain why two contracts remain open.

## All chapters

- [Installation & Setup](#installation-and-setup) · [Getting Started](#getting-started) · [Market Data](#market-data)
- [Strategy Development](#strategy-development) · [Backtesting](#running-backtests) · [Reports](#reading-reports)
- [Charts](#charts-and-visualization) · [Research Workflow](#research-workflow) · [Troubleshooting](#workbench-answers)

<a id="installation-and-setup"></a>

### Installation & Setup

- [U \[Installation & Setup\] Install Quanta Workbench Community on Ubuntu](setup/install_community.md)
- [U \[Installation & Setup\] Locate Strategies, Market Data and Exported Results](setup/workspace_files.md)
- [U \[Installation & Setup\] Back Up Your Workspace and Verify an Upgrade](setup/upgrade_check.md)

<a id="getting-started"></a>

### Getting Started

- [U \[Getting Started\] Run Your First Backtest with Sample Data](one_fill.md)
- [U \[Getting Started\] Import and Verify Historical Market Data](data_to_bars.md)
- [U \[Getting Started\] Trace a Simulated Trade Across a Trading Break](first_backtest.md)

The first example includes both practice files. The [historical trading break example](first_backtest.md) needs your own matching prices to reproduce the trade.

<a id="market-data"></a>

### Market Data

[Already have a CSV?](data_to_bars.md#2-preview-then-import) Preview it, import it once and [check a saved bar](data_to_bars.md#3-check-the-stored-rows). You can reuse the bars in later backtests.

- [U \[Market Data\] Download Daily Stock Data from Massive](massive.md)
- [U \[Market Data\] Download One-Minute Stock Data from Alpaca](alpaca.md)
- [U \[Market Data\] Import CSV Files Without Configuring Datafeed](datafeed_settings.md)

[Choose a free data source or use your own CSV](provider_setup.md). Prepare the CSV outside Community 0.1.12. The short provider samples let you verify an import.

<a id="strategy-development"></a>

### Strategy Development

- [U \[Strategy Development\] Create a Working Copy of a Python Strategy](strategy/strategy_copy.md)
- [U \[Strategy Development\] Test Entry Conditions at the Threshold](strategy/entry_check.md)
- [U \[Strategy Development\] Troubleshoot a Strategy with No Fills](strategy/debug_strategy.md)

<a id="running-backtests"></a>

### Backtesting

- [U \[Backtesting\] Set the Contract, Bar Interval and Date Range](backtests/run_range.md)
- [U \[Backtesting\] Configure Commission, Slippage and Contract Settings](backtests/cost_inputs.md)
- [U \[Backtesting\] Verify the Settings Used in a Completed Backtest](backtests/run_checks.md)

Try [375 bars over five days](backtests/run_range.md#five-days) to see a drawdown or [400,000 bars over 1,000 sessions](backtests/run_range.md#long-run) to check a longer replay. [All practice files](../data/README.md#choose-a-practice-file) use **LOCAL**.

<a id="reading-reports"></a>

### Reports

- [U \[Reports\] Reconcile Simulated Fills and Closing Positions](reports/reconcile_fill.md)
- [U \[Reports\] Verify Net Return and Maximum Drawdown](reports/read_metrics.md)
- [U \[Reports\] Export Trades and Daily Results and Record Backtest Settings](reports/save_report.md)

Use [fill reconciliation](reports/reconcile_fill.md) for the one-day exercise and [return and drawdown checks](reports/read_metrics.md) for five days. Save your exports before starting another run.

<a id="charts-and-visualization"></a>

### Charts & Visualization

- [U \[Charts\] Trace Equity Changes on Days Without Trades](charts/equity_curve.md)
- [U \[Charts\] Identify Drawdown and Recovery Periods](charts/drawdown_path.md)
- [U \[Charts\] Plot Simulated Trades Against Minute Prices in a Spreadsheet](charts/price_context.md)

The [equity](charts/equity_curve.md) and [drawdown](charts/drawdown_path.md) guides use the report charts. The [minute-price plot](charts/price_context.md) uses a separate spreadsheet.

<a id="research-workflow"></a>

### Research Workflow

- [U \[Research Workflow\] Record Backtest Inputs and Results](research/run_record.md)
- [U \[Research Workflow\] Repeat a Baseline Backtest After Changing Commission](research/repeat_run.md)
- [U \[Research Workflow\] Prepare a Backtest for Independent Reproduction](research/research_review.md)

<a id="workbench-answers"></a>

### Troubleshooting

- [U \[Troubleshooting\] Resolve an Empty Strategy List](answers/empty_strategy_list.md)
- [U \[Troubleshooting\] Locate Missing Historical Bars After CSV Import](answers/find_my_bars.md)
- [U \[Troubleshooting\] Identify Differences Between Backtest Results](answers/compare_runs.md)

[Ask a question or report a problem](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml) · [What to include](../../../SUPPORT.md#workbench-preview)

## Choose your next task

- **Use my own prices** — [Check a CSV](data_to_bars.md) or [choose a data source](provider_setup.md). [Verify the run settings](backtests/run_checks.md) before comparing results.
- **Change an entry rule** — [Make a copy](strategy/strategy_copy.md) and [test its threshold](strategy/entry_check.md).
- **Explore a drawdown** — [Run five days](backtests/run_range.md#five-days), [read the figures](reports/read_metrics.md) and [trace the loss](charts/equity_curve.md).
- **Repeat a study** — [Record the inputs](research/run_record.md), [repeat the control](research/repeat_run.md) and [ask a second reader](research/research_review.md).
- **Get unstuck** — [Empty strategy list](answers/empty_strategy_list.md) · [Missing bars](answers/find_my_bars.md) · [Different results](answers/compare_runs.md) · [No fills](strategy/debug_strategy.md)

[Back to the first exercise](#start-here) · [All chapters](#all-chapters)

## Further reading

For a closer look at trade costs, strategy code or timing, browse the [T · Technical Articles](../engineering/README.md).

## Compare moving average settings

This separate exercise uses the earlier development screenshots. It requires your own matching **DoubleMaStrategy** file with `fast_window` and `slow_window` parameters. Community 0.1.12 does not supply this class. If it is absent, use the [One-fill exercise](one_fill.md) instead. Only compare runs of the same strategy version.

<details>
<summary>Open the optional comparison with your own strategy and price file</summary>

With that class loaded, test fast averages of 8, 10 and 12 bars. Keep the slow average at 20 bars.

<details>
<summary>Jump to a step</summary>

1. [Get data from your provider](#1-download-the-data)
2. [Install and open Workbench](#2-install-and-open-workbench)
3. [Import the minute bars](#3-import-the-minute-bars)
4. [Run the baseline](#4-run-the-baseline)
5. [Read the report](#5-read-the-report)
6. [Compare three settings](#6-compare-three-settings)
7. [Open a second report](#7-open-a-second-report)

</details>

## 1. Download the data

Export one-minute bars for one instrument from your market data provider. Check the [CSV format](../data/README.md#read-the-csv-format) and note the source time zone.

The screenshots and results below use a [historical example](../data/README.md#data-source). Your dates, bar count and results will depend on your file.

## 2. Install and open Workbench

For the short exercise, [The 75-bar guide](one_fill.md) has both files and all the steps. Continue below only if you have the separate moving average strategy for this comparison.

The desktop preview is available by invitation. There is no public installer yet.

1. [Request an invitation](../../../GETTING_STARTED.md#early-access) with your operating system and a question you want to test.
2. Once you have the Ubuntu `.deb` file, [install it in Terminal](setup/install_community.md#install-the-deb-in-terminal). This works even if double-clicking opens Archive Manager.
3. Launch **Quanta Workbench Community** from your applications menu. If a folder trust prompt appears, [check the workspace first](setup/install_community.md#open-the-installed-application). If a previous workspace opens, choose **Quanta → Welcome**.
4. Choose **Skip** if **Account** appears. If necessary, save your reviewed strategy file in the **strategies** folder and reopen the app. Select **Import Market Data** to open **Data Manager**.

![Welcome screen with Import Market Data in the lower left of the four tasks](../welcome.png)

<sub>These screenshots show the desktop development build. Window sizes and date formats may vary.</sub>

## 3. Import the minute bars

In **Data Manager**, select **View CSV** and open the CSV you exported. The Terminal previews up to 50 rows. To import the file, return to the **Data Manager** tab.

> **Before importing**
>
> Check **Data Inventory** if you have used this instrument before. Importing replaces bars with the same symbol, exchange, interval and timestamp.

Select **Import CSV → Choose CSV…** and choose the same file again. Match the fields to your file. The table shows the example settings.

| Field | Value |
| --- | --- |
| Symbol | `rb99` in lowercase |
| Exchange | `SHFE` |
| Interval | `1 minute` |
| Source time zone | `Asia/Shanghai` |

Select **Import** once and wait for the confirmation.

![Import CSV dialog after a successful import of 427,664 bars, with Backtest With These Bars visible](import_complete.png)

Compare the imported count with the number of bars in your file.

<details>
<summary>What if Workbench reports 4,996 gaps?</summary>

The gap check flags intervals longer than one minute. A gap can include a session break or a weekend. Compare gaps with the source and the trading calendar before treating them as missing prices.

</details>

Select **Backtest With These Bars** in the confirmation dialog. This opens **Backtest Manager** and fills the contract, interval and date range. Until you complete a new test, the previous report can still appear below the form.

## 4. Run the baseline

For the historical one-day example, [Use its own run settings](first_backtest.md#3-run-just-one-day). The moving-average comparison below uses a separate strategy and the full range.

Continue only if **DoubleMaStrategy** is already available. Otherwise, follow [Run the public example](one_fill.md). In **Run setup**, select **DoubleMaStrategy**. Selecting the strategy loads its starting parameters. A fast average reacts to recent prices sooner than a slow one. This strategy uses crossings between the two averages to change position.

![Run setup for DoubleMaStrategy with the initial 10 and 20 bar windows](run_setup.png)

| Field | First run | What to check |
| --- | --- | --- |
| Contract and interval | `rb99.SHFE` at `1 minute` | Match the imported series. |
| From and To | Keep the imported dates | In Shanghai time these are `2018-01-02` and `2023-03-30`. If **Data time zone** differs, use the dates shown in **Historical Bars**. |
| Commission rate | `0.0001` | Enter a decimal. This means 0.01% of traded value. |
| Slippage | `1` | One price unit per contract traded. |
| Contract multiplier | `10` | Multiplier used to calculate profit, loss and trading costs. |
| Tick size | `1` | Minimum price increment assumed for this test. |
| Initial capital | `1000000` | Starting account value. |

### Strategy parameters

Paste the following values into **Strategy parameters (JSON)**. A 10-bar window uses ten one-minute observations.

```json
{"fast_window": 10, "slow_window": 20}
```

Select **Run Backtest**. Follow **Logs** in the Terminal until you see **Backtest completed**. Scroll down in **Backtest Manager** to find **Backtest report** below the form if your window is narrow.

## 5. Read the report

Use [Reports](#reading-reports) for the practice files. For the historical day, start with [One trade and its costs](first_backtest.md#5-reconcile-the-daily-result-and-keep-a-copy). With a longer history, use the charts below to identify periods worth investigating.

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
> The next completed run replaces the report. Save the results first. For the moving average exercise, record the 10/20 values in the [comparison table](#comparison-table).

To keep the underlying data on your computer, use **Download trades ↓** when fills exist and expand **Daily results → Save CSV ↓**. Both export data rows only.

[Reconcile costs by hand](https://github.com/quantatier-apps/community/discussions/22) · [Check closing equity](https://github.com/quantatier-apps/community/discussions/23) · [Explain a changed result](answers/compare_runs.md)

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

[Open Troubleshooting](#workbench-answers) for strategy loading, data or differences between two runs.

| What you see | What to do |
| --- | --- |
| Only 50 rows are visible | **View CSV** is a preview. Use **Import CSV** to load the file. |
| Import fails because a close is below the low | Check the flagged row against your provider’s records and the [CSV requirements](../data/README.md#read-the-csv-format). |
| No backtest button after import | Check the import confirmation and **Logs**. If you closed the dialog, choose **Quanta → Welcome → Run a Backtest** and enter the series and dates manually. |
| A ranking table without charts | Copy the chosen parameter values into the form and select **Run Backtest**. |

If the problem persists, [get help with Workbench](../../../SUPPORT.md#workbench-preview). Include the step number and any error message.

</details>

---

[All chapters](#all-chapters) · [Technical Articles](../engineering/README.md) · [Issues](https://github.com/quantatier-apps/community/issues/new/choose)
