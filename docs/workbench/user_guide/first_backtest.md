<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [U01 · Getting Started](README.md#getting-started)</sub>

<a id="trace-a-simulated-fill-across-a-trading-break"></a>

# U01C · Trace a simulated fill across a trading break

**Historical case · Community 0.1.12**

You can check the calculations here without a download. The original price file is unavailable. For a complete local exercise, [use the 75 invented bars in U01A](one_fill.md).

Why did a signal at 11:30 produce a fill at 13:30? Follow one order from a minute file to the daily result. Then change only the slippage assumption and predict the new result before pressing **Run Backtest** again.

To follow the trade on paper, [go directly to step 4](#4-trace-the-fill). Replaying the exact result requires matching [historical prices and timestamps](../data/README.md#data-source). Your own export may give a different fill.

## 1. Open the preview and save the strategy

1. Follow [U04A · Install the Ubuntu preview](setup/install_community.md) if you need to set up the application.
2. Use the [practice strategy from U01A](one_fill.md#load-the-strategy). If you already have **MovingAverageThresholdStrategy** with the three-point threshold, use that copy.
3. Return here once the class appears in **Run setup**. This historical exercise uses your own minute file and the dates below.

## 2. Match your data and clock

Follow [U01B · Check your data before the first backtest](data_to_bars.md) to import and inspect the bars. Select your own series at **1 minute**. The example uses `rb99.SHFE`. If it’s already in **Data Inventory**, check the series before importing another copy. Importing replaces matching bars.

The figures below use `Asia/Shanghai`. If **Data Manager → Data time zone** shows that value and your file matches the example, select **2 January 2018** in **Historical Bars** and choose **View Bars**. Expect 345 rows from 09:00 through 22:59.

If **Data time zone** differs, keep your settings. Use the dates shown in **Historical Bars** and compare the same minutes. A session can cross midnight on your screen, changing the daily totals. Always set **Source time zone** to match the file. [T04B · Time Zones and Trading Days](../technical_reference/time_zones_and_trading_days.md) gives a worked example.

## 3. Run just one day

Choose **Quanta → Welcome → Run a Backtest**. If you’re still in the import confirmation, **Backtest With These Bars** also opens Backtest Manager. It transfers the full imported range, so set **both** dates again.

In **Run setup**, select the strategy first. Its name in the list is the class name, which differs from the filename.

| Field | Enter |
| --- | --- |
| Strategy | `MovingAverageThresholdStrategy` |
| Contract and Interval | `rb99.SHFE` and `1 minute` |
| From and To | `2018-01-02` in both fields for Shanghai time. For other time zones, use the dates you checked in step 2. |
| Commission rate (decimal) | `0.0001` (0.01% of traded value) |
| Slippage (price units) | `1` |
| Contract multiplier | `10` |
| Tick size | `1` |
| Initial capital | `1000000` |
| Strategy parameters (JSON) | `{}` |

![Run setup for the one-day test with both dates set to January 2, 2018](../strategy_essentials/run_setup.png)

*Screenshots show the development preview. Your date format may differ.*

Select **Run Backtest**. Wait for a new **Backtest completed** message in **Logs**. If the run failed, stop before reading or exporting a report. The **Backtest report** appears below the form. Expand **Run assumptions and metric definitions** to check the run before reading the numbers.

## 4. Trace the fill

Select **Trades**. Find one opening buy for **two contracts at 3856**, on the **13:30** bar. One execution can fill two contracts.

![Trades shows one LONG OPEN fill for two contracts at 3856](../strategy_essentials/trade_row.png)

The strategy checks each 15-minute close against the average of the last two completed 30-minute closes. It submits one buy limit when the difference first reaches three points or more.

- **11:29** is the label on the minute that finishes at **11:30**. Its close, 3856.1753, triggers the rule. A tick size of 1 rounds the buy limit to 3856.
- **13:30** is the next row in the file. Its open is 3856.9233 and its low is 3853.9949. The simulator fills the order at its limit. The timestamp identifies the minute. These bars cannot establish the exact second.

For the calculations, see [T02C · Check the signal](https://github.com/quantatier-apps/community/discussions/26) and [T02D · Verify the fill](https://github.com/quantatier-apps/community/discussions/27).

## 5. Reconcile the daily result and keep a copy

Return to **Backtest Manager → Daily results**. Look for an opening position of 0 and a closing position of 2. Both contracts remain open. In the historical example the final close was 3847.106. To check yours, choose **Save CSV ↓** and read `close_price` in the daily file.

| Check | Calculation | Account units |
| --- | --- | ---: |
| Gross P&L | (3847.106 − 3856) × 2 × 10 | −177.880 |
| Commission paid | 3856 × 2 × 10 × 0.0001 | 7.712 |
| Slippage cost | 1 × 2 × 10 | 20.000 |
| Net P&L | −177.880 − 7.712 − 20 | **−205.592** |

![The P&L after costs card shows a rounded net loss of 205.59](../strategy_essentials/report_costs.png)

The card shows costs as deductions. The daily CSV gives the amounts charged. Count each cost once.

**Save both tables before starting a new run or closing the app.** The next completed run replaces the report. Use **Download trades ↓** in the report header and **Daily results → Save CSV ↓**. Choose where to save each file. The save dialogs suggest `quanta_backtest_trades.csv` and `quanta_daily_results.csv`. Give each run its own folder. Keep a separate record of the strategy file, assumptions, data source, dates and time zone. Each CSV preserves one table. You need those notes to reconstruct the run.

## 6. Change one assumption

Set **Slippage** to `2` and leave everything else unchanged. How much should the extra price unit cost on two contracts? Run again and compare the two exports.

<details>
<summary>Check your prediction</summary>

The fill time, price and volume stay the same. Slippage is charged separately. The cost rises from 20 to 40, so net P&L falls by **20** to **−225.592**. A one-day result lets you check the calculation. It tells you little about performance across other market conditions.

</details>

## If the numbers differ

| What you see | What to check first |
| --- | --- |
| No strategy classes were loaded | Check the saved `.py` file, its folder and **Logs**. Quit and reopen Workbench after saving it. |
| Too many dates or no rows | Check both dates against **Historical Bars**, the case of `rb99`, the one-minute interval and **Data time zone**. |
| No fill or a different fill | Check the three-point rule, the two rows around the break and the replay log. |
| Matching fill, different net result | Compare the closing position and price, multiplier, decimal commission rate and slippage. |

[Get help with the preview](../../../SUPPORT.md#workbench-preview). Include the step, version, operating system, time zone and first mismatch. Keep private strategies, credentials, account information and restricted market data out of public posts.

---

**Next → [Compare a rule change with a cost change](answers/compare_runs.md)**

[All chapters](README.md#all-chapters) · [U01 · Getting Started](README.md#getting-started) · [Start here](README.md)

Related guides · [U01B · Check your data](data_to_bars.md) · [T02 · Writing a Strategy](../engineering/README.md#writing-a-strategy) · [T01B · Check trade costs](https://github.com/quantatier-apps/community/discussions/22)
