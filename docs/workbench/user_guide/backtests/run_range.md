<sub>[Workbench Documentation](../README.md) / [Backtesting](../README.md#running-backtests)</sub>

# U [Backtesting] Set the Contract, Bar Interval and Date Range

A single day can show you one execution. To see what the same open position does over several days, use this five-day practice file. Expect **one buy, five daily rows and a position of two at the end**.

Already comfortable with a short run? [Try 400,000 minutes over 1,000 sessions](#long-run).

<a id="five-days"></a>

## Run the five-day example

1. Load the original `MovingAverageThresholdStrategy` using [Prepare the example](../one_fill.md#prepare-the-example). Keep the three-point entry rule. If you made a working copy, select the original for this exercise.
2. Save [demo05_LOCAL_1m.csv](../../data/demo05_LOCAL_1m.csv). On GitHub choose **Download raw file**. These are invented prices. Each date has 75 minutes from 09:00 to 10:14. Choose **LOCAL** for this fictional instrument.
3. Choose **Quanta → Welcome → Import Market Data**. Check **Data Inventory** first. If `demo05.LOCAL` is in use for other work, stop here. Importing replaces matching bars. If you already imported the exercise, [check the saved bars](../data_to_bars.md#3-check-the-stored-rows). Otherwise choose **Import CSV** and enter `demo05`, `LOCAL` and **1 minute**. For this practice file, match **Source time zone** to **Data time zone**. For real prices, use the time zone of the file.
4. Check for **375 bars**. In this file, the four longer intervals reported in **Logs** each run from 10:14 one day to 09:00 the next. All 75 minutes within each practice day are present. For real data, check gaps against the source and the trading calendar.

In the import confirmation, choose **Backtest With These Bars**. If you’ve closed it, choose **Quanta → Welcome → Run a Backtest**. Select the original strategy first and check every field.

> **Check which report you’re reading.** The shortcut fills in the contract, interval and dates. The report below the form may still show `demo01.LOCAL` from your previous run. Save that result first if you need it.

| Run setup | Value |
| --- | --- |
| Contract and interval | `demo05.LOCAL`, `1 minute` |
| From and To | `2026-01-12` through `2026-01-16` |
| Commission rate and slippage | `0.0001` and `1` |
| Contract multiplier and tick size | `10` and `1` |
| Initial capital and Strategy parameters (JSON) | `1000000` and `{}` |

1. Choose **Run Backtest**. Wait for a new **Backtest completed** entry in **Logs**. Scroll below the form and confirm the report says **demo05.LOCAL**, **12–16 January 2026** and **5 sessions**.
2. Open **Trades**. Look for one buy of two contracts at 107 at 10:00 on 12 January.
3. Return to **Backtest Manager**. Use **Download trades ↓** in the report header. Scroll down, expand **Daily results** and choose **Save CSV ↓**. [Save both tables](../reports/save_report.md) in `five_days`.
4. Open `quanta_daily_results.csv` and read **`close_price`**. The five closes are **110, 114, 106, 108 and 116**. The screen’s **Closing position** column counts contracts and stays at 2 every day.

<details>
<summary>See the five-day report and the daily export button</summary>

![The report header shows demo05.LOCAL and five sessions. The recovery is marked on 16 January.](../screens/five_day_report.png)

![Daily results shows a Closing position of two on five dates. Save CSV is above the rows on the right.](../screens/daily_export.png)

</details>

Keep this report open to [check the return and drawdown](../reports/read_metrics.md).

## Set a narrower range

**Optional.** After saving the five-day run, keep **From** unchanged and move **To** back to 15 January. Choose **Run Backtest** again. Save this result in `four_days`. Expect the same entry and four daily net values of 39.786, 80, −160 and 40. To see the recovery, [restore 16 January and rerun](../charts/drawdown_path.md). Moving the start past Monday would remove the original entry from the test. A new run starts from its own initial position.

For your own data, set the interval to the stored bars. This strategy calculates 15-minute and 30-minute values from the one-minute input.

<a id="long-run"></a>

## Run 400,000 minutes over 1,000 sessions

Use this exercise to check whether the whole file reached the report. The practice strategy buys once and holds, so the **daily results** tell you more about coverage than the number of trades.

1. Save your previous exports. Open [demo99_LOCAL_1m.csv](../../data/demo99_LOCAL_1m.csv) (26.2 MB) and choose **Download raw file**. GitHub may skip the preview for a file this large. Use the original [MovingAverageThresholdStrategy](../one_fill.md#prepare-the-example).
2. In **Data Manager**, check **Data Inventory** for `demo99.LOCAL`. Importing replaces matching bars. If you already imported this file, skip to step 4.
3. Choose **Import CSV → Choose CSV…**. Select the file, enter `demo99` in **Symbol** and choose **LOCAL** and **1 minute**. Match **Source time zone** to **Data time zone**. Choose **Import** once, wait for confirmation, then choose **Close**.
4. In **Data Inventory**, select `demo99.LOCAL` and confirm **400,000 bars**. In **Historical Bars**, set both dates to 3 January 2022 and choose **View Bars**. The 09:00 open should be **1,994**. Repeat for 31 October 2025. On the last page, the 15:39 close should be **2,192**.
5. Choose **Quanta → Welcome → Run a Backtest**. Use the [same strategy, costs and capital as the five-day run](#five-days). Enter `demo99.LOCAL`, **1 minute**, **From** `2022-01-03` and **To** `2025-10-31`. Choose **Run Backtest** and wait for **Backtest completed** in **Logs**.

**Why does the import report 999 gaps?** Each synthetic session runs from 09:00 to 15:39, Monday through Friday. There are 400 consecutive minutes in each session and 999 breaks between sessions. This schedule ignores exchange holidays.

| Check | Expected result with slippage 1 |
| --- | --- |
| Report | `demo99.LOCAL` and 1,000 sessions |
| Trades | One buy of two contracts at 1,997 on 3 January 2022 at 10:00 |
| [Daily CSV](../reports/save_report.md) | 1,000 data rows, final position 2, final balance 1,003,876.006 |

You can check the result by hand. The open position gained (2,192 − 1,997) × 2 × 10 = 3,900. Subtract 3.994 in commission and 20 in slippage to get **3,876.006 net**. These prices were generated entirely for the exercise.

<details>
<summary>Compare your report with the 1,000-session example</summary>

The report rounds ending equity to **1,003,876.01**. The daily CSV keeps the extra decimal place.

![Community report for demo99.LOCAL showing 1,000 sessions, one fill and ending equity of 1,003,876.01](../screens/long_report.png)

</details>

---

**Next → [Save the report before another run](../reports/save_report.md)**

[All chapters](../README.md#all-chapters) · [Backtesting](../README.md#running-backtests) · [Start here](../README.md)

Using the single-day example? [Check trading costs](cost_inputs.md)

Related reading · [Input Bar Intervals and Strategy Callback Timing](https://github.com/quantatier-apps/community/discussions/29) · [Time Zones and Trading Day Boundaries](../../technical_reference/time_zones_and_trading_days.md)
