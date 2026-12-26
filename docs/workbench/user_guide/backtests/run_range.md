<sub>[Workbench Documentation](../README.md) / [U06 · Running Backtests](../README.md#running-backtests)</sub>

# U06A · Set the contract, bar interval and test dates

A single day can show you one execution. To see what the same open position does over several days, use this five-day practice file. Expect **one buy, five daily rows and a position of two at the end**.

<a id="five-days"></a>

## Run the five-day example

1. Load the original `MovingAverageThresholdStrategy` using [U01A · Prepare the example](../one_fill.md#prepare-the-example). Keep the three-point entry rule. If you made a working copy, select the original for this exercise.
2. Save [demo05_SHFE_1m.csv](../../data/demo05_SHFE_1m.csv). On GitHub choose **Download raw file**. These are invented prices. Each date has 75 minutes from 09:00 to 10:14. The exchange label serves only to identify this exercise.
3. Choose **Quanta → Welcome → Import Market Data**. In **Data Manager**, check **Data Inventory** first. Importing replaces matching bars. If `demo05.SHFE` is already in use for other work, stop here. If the exercise is already stored, verify the count and dates. Otherwise use **Import CSV** with symbol `demo05`, exchange `SHFE`, interval **1 minute** and the same source time zone as **Data time zone**. This file was made for that convention. For market data, use the actual source clock.
4. Check for **375 bars**. In this file, the four longer intervals reported in **Logs** each run from 10:14 one day to 09:00 the next. All 75 minutes within each practice day are present. For real data, check gaps against the source and the trading calendar.

In the import confirmation, choose **Backtest With These Bars**. If you’ve closed it, choose **Quanta → Welcome → Run a Backtest**. Select the original strategy first and check every field.

> **Check which report you’re reading.** The shortcut fills in the contract, interval and dates. The report below the form may still show `demo01.SHFE` from your previous run. Save that result first if you need it.

| Run setup | Value |
| --- | --- |
| Contract and interval | `demo05.SHFE`, `1 minute` |
| From and To | `2026-01-12` through `2026-01-16` |
| Commission rate and slippage | `0.0001` and `1` |
| Contract multiplier and tick size | `10` and `1` |
| Initial capital and Strategy parameters (JSON) | `1000000` and `{}` |

1. Choose **Run Backtest**. Wait for a new **Backtest completed** entry in **Logs**. Scroll below the form and confirm the report says **demo05.SHFE**, **12–16 January 2026** and **5 sessions**.
2. Open **Trades**. Look for one buy of two contracts at 107 at 10:00 on 12 January.
3. Return to **Backtest Manager**. Use **Download trades ↓** in the report header. Scroll down, expand **Daily results** and choose **Save CSV ↓**. [Save both tables](../reports/save_report.md) in `five_days`.
4. Open `quanta_daily_results.csv` and read **`close_price`**. The five closes are **110, 114, 106, 108 and 116**. The screen’s **Closing position** column counts contracts and stays at 2 every day.

<details>
<summary>See the five-day report and the daily export button</summary>

![The report header shows demo05.SHFE and five sessions. The recovery is marked on 16 January.](../screens/five_day_report.png)

![Daily results shows a Closing position of two on five dates. Save CSV is above the rows on the right.](../screens/daily_export.png)

</details>

Keep this report open to [check the return and drawdown](../reports/read_metrics.md).

## Set a narrower range

**Optional.** After saving the five-day run, keep **From** unchanged and move **To** back to 15 January. Choose **Run Backtest** again. Save this result in `four_days`. Expect the same entry and four daily net values of 39.786, 80, −160 and 40. To see the recovery, [restore 16 January and rerun](../charts/drawdown_path.md). Moving the start past Monday would remove the original entry from the test. A new run starts from its own initial position.

For your own data, set the interval to the stored bars. This strategy calculates 15-minute and 30-minute values from the one-minute input.

---

**Next → [Save the report before another run](../reports/save_report.md)**

[All chapters](../README.md#all-chapters) · [U06 · Running Backtests](../README.md#running-backtests) · [Start here](../README.md)

Using the single-day example? [U06B · Check trading costs](cost_inputs.md)
