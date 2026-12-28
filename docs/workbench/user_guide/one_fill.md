<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [U01 · Getting Started](README.md#getting-started)</sub>

<a id="your-first-backtest-with-75-one-minute-bars"></a>

# U01A · Your first backtest with 75 one-minute bars

Run a strategy on your desktop, find **one simulated buy of two contracts at 107**, then check why the day ends with a loss of **60.214**. Both practice files and all the steps are here. You do not need to write Python.

## Prepare the example

Open **Quanta Workbench Community 0.1.12** on Ubuntu. [Install the preview](setup/install_community.md) if needed. If the folder trust prompt appears, choose **Trust Folder & Continue** only for a folder whose contents you trust. If **Account** appears, choose **Skip**. This exercise works offline once you have the files below.

| Save this file | What to do with it |
| --- | --- |
| [demo01_LOCAL_1m.csv](../data/demo01_LOCAL_1m.csv) | Keep it in Downloads. You will import these 75 invented prices into Data Manager. |
| [moving_average_threshold_strategy.py](examples/moving_average_threshold_strategy.py) | Review the example, then put one copy in the **strategies** folder. You can also copy it from this page. |

On GitHub, open each file and choose **Download raw file**. If your browser displays text, save the file under the exact name shown above. Check that the filenames end in `.csv` and `.py`. Choose **LOCAL** for this fictional instrument. You need no broker or market data key.

## Load the strategy

A fresh installation has an empty strategy list. The example checks each completed 15-minute bar. It buys once when the close is at least three points above the average of the last two completed 30-minute closes. Keep the threshold at 3.

In Ubuntu Files, copy the reviewed `moving_average_threshold_strategy.py` into the **strategies** folder shown in Workbench Explorer. The default is `~/strategies`, inside your home folder. If the file or class already exists, check it before continuing. Keep your original work safe and avoid loading the same class twice.

<details>
<summary>View the complete strategy or paste it instead of downloading the file</summary>

If you already placed the file in **strategies**, skip the paste step. Otherwise, choose **Quanta → Welcome → Develop a Strategy** and replace the editor contents with the entire example below.

```python
from quantaworkbench_ctastrategy import CtaTemplate


class MovingAverageThresholdStrategy(CtaTemplate):
    # One entry per run. Leave the position open at the end.
    def on_init(self):
        self.order_ids = []
        self.fill_price = None

    # Use two completed half hours, even at a quarter past.
    def reference_price(self):
        if not self.ta.ready(interval="30m", bars=2):
            return None
        return self.ta.sma(period=2, interval="30m")

    # Check the spread once per completed 15-minute bar.
    def on_15min_bar(self, bar):
        average = self.reference_price()
        if average is None or self.order_ids:
            return
        if bar.close_price - average >= 3:
            self.order_ids = self.buy(price=bar.close_price, volume=2)

    # Read the execution price only after a fill arrives.
    def on_trade(self, trade):
        self.fill_price = trade.price
```

Press **Ctrl+Shift+S** for **Save As**, select **strategies** and save as `moving_average_threshold_strategy.py`. If you already pressed **Ctrl+S**, the editor may have saved the example under its default name `my_strategy.py`. Select that file in Explorer and press **F2** to rename it if the target name is free.

</details>

Quit Workbench and reopen it. Choose **Quanta → Welcome → Run a Backtest**. Under **Run setup → Strategy**, look for **MovingAverageThresholdStrategy**. The class name confirms the file loaded. You’ll run it after importing the prices. [Still empty? Check the strategy folder and Logs.](answers/empty_strategy_list.md)

## Check the data before running

1. Choose **Quanta → Welcome → Import Market Data**. In **Data Manager**, note **Data time zone**. Keep that setting.
2. Choose **View CSV** and open `demo01_LOCAL_1m.csv`. The preview shows the first 50 rows. Return to the **Data Manager** tab. You still need to import the file.
3. Check **Data Inventory**. If `demo01.LOCAL` is absent, continue to step 4. If those practice bars are already there, [check the imported minutes](#check-the-imported-minutes). Stop if you use the same contract and interval for other work. An import replaces matching bars.
4. Choose **Import CSV → Choose CSV…**, select the same file again and enter these values.

| Field | Value |
| --- | --- |
| Symbol | `demo01` in lowercase |
| Exchange | `LOCAL` |
| Interval | `1 minute` |
| Source time zone | For this practice file, enter the **Data time zone** you noted in step 1, such as `UTC` or `Asia/Shanghai`. |

Choose **Import** once. Expect **75 bars**, then choose **Close**.

### Check the imported minutes

1. Select **Data Inventory → 1 minute → LOCAL → demo01.LOCAL**. If necessary, choose **Refresh**.
2. In **Historical Bars**, set both dates to **9 January 2026** (shown as `01/09/2026` for `mm/dd/yyyy`) and choose **View Bars**.
3. Scroll to **09:59**. The close should be **108** and the next minute should open at **107**. The last minute is 10:14.

The backtest uses these saved bars. You can [find them again after reopening Workbench](setup/workspace_files.md) without importing the file again.

<details>
<summary>See the import confirmation with 75 bars</summary>

![Import CSV reports 75 one-minute bars from 09:00 to 10:14. This example uses Asia/Shanghai.](screens/practice_import.png)

</details>

[U02B · Only seeing 50 rows?](answers/find_my_bars.md)

## Run the baseline

Choose **Quanta → Welcome → Run a Backtest**. Select the strategy first, then check every field.

| Field | Value |
| --- | --- |
| Strategy | `MovingAverageThresholdStrategy` |
| Contract and interval | `demo01.LOCAL`, `1 minute` |
| From and To | 9 January 2026 in both fields |
| Commission rate | `0.0001` (0.01% of traded value) |
| Slippage | `1` price unit |
| Contract multiplier and tick size | `10` and `1` |
| Initial capital | `1000000` |
| Strategy parameters (JSON) | `{}` |

1. Choose **Run Backtest**. Wait for a new **Backtest completed** message in **Logs**. If you see an error, [check the run](strategy/debug_strategy.md) before using any figures.
2. Scroll below **Run setup** to **Backtest report**. Check the heading for **demo01.LOCAL** and **9 Jan 2026**. Expand **Run assumptions and metric definitions** to check slippage 1. Editing the form alone can leave the old report on screen.
3. Choose **Trades** beside the run controls. Look for one row at **10:00** with **LONG**, **OPEN**, **Qty 2** and **Price 107**.
4. Return to the **Backtest Manager** tab. Scroll down and expand **Daily results**. Look for **Fills 1** and **Closing position 2**. Scroll right for **Net P&L −60.21**.

<details>
<summary>Compare your Trades tab with the completed run</summary>

![Trades shows one opening buy of two contracts at 107 at 10:00. Logs shows Backtest completed.](screens/practice_trade.png)

</details>

## Explain the fill

The first two completed 30-minute bars close at 100 and 108. Their average is 104. At 10:00 the latest completed 15-minute close is 108. The difference of four clears the three-point threshold. The strategy submits a buy limit at 108 for two contracts.

The signal uses the close of the 09:59 row. The next minute opens at 107, so the simulator fills the buy at that better price. Both contracts remain open. The last close of 105 values the position at the end of the sample.

| Daily result | Calculation | Amount |
| --- | --- | ---: |
| Gross P&L | (105 − 107) × 2 × 10 | −40.000 |
| Commission | 107 × 2 × 10 × 0.0001 | 0.214 |
| Slippage cost | 1 × 2 × 10 | 20.000 |
| Net P&L | −40 − 0.214 − 20 | **−60.214** |

## Keep the evidence and change one number

Save the two tables in a folder named `slippage_1` before changing the form or quitting.

| Where to click | File to keep | What to check |
| --- | --- | --- |
| **Download trades ↓** in the report header | `quanta_backtest_trades.csv` | One row, `price` 107 and `volume` 2 |
| **Daily results → Save CSV ↓** | `quanta_daily_results.csv` | `close_price` 105, `net_pnl` −60.214 and `balance` 999,939.786 |

The daily CSV includes the closing price and more decimal places than the screen. Keep a copy of the [run settings with both exports](reports/save_report.md). You have completed your first backtest.

**Optional experiment.** Change only **Slippage** to `2`. Choose **Run Backtest** again, confirm completion and check **Run assumptions and metric definitions** for slippage 2. Save both tables to `slippage_2`.

<details>
<summary>Check the second result</summary>

The trade rows match. Slippage cost increases from 20 to 40. Net P&L is **−80.214**. Ending equity falls from 999,939.786 to 999,919.786. If the trade changes, compare the input rows, time zone, strategy and dates before attributing the difference to costs.

</details>

This checks an accounting rule on invented prices. It cannot tell you whether the strategy has an edge. If you [need help](../../../SUPPORT.md#workbench-preview), share the first mismatch and the step where you found it. Keep private market data, credentials and strategy files on your computer.

Use the files in `slippage_1` to [check the position](reports/reconcile_fill.md). To see the baseline report on screen again, set slippage to `1`, choose **Run Backtest** and wait for a new **Backtest completed** message.

---

**Next → [Check the exports from both runs](reports/save_report.md)**

[All chapters](README.md#all-chapters) · [U01 · Getting Started](README.md#getting-started) · [Start here](README.md)

Related guides · [U04B · Locate your files after reopening](setup/workspace_files.md) · [U01B · Check your own data](data_to_bars.md) · [U06A · Try five days](backtests/run_range.md#five-days) · [U02C · Why did my backtest change?](answers/compare_runs.md)
