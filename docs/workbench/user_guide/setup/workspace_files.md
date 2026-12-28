<sub>[Workbench Documentation](../README.md) / [U04 · Installation & Setup](../README.md#installation-and-setup)</sub>

# U04B · Find your strategy, market data and results after reopening

On reopening, you can still select your saved strategy and query imported bars. **Run setup** can return to its defaults, and the previous interactive report may be gone. Use the [U01A baseline](../one_fill.md#run-the-baseline) with slippage of 1. If you already tried slippage of 2, open the copies in `slippage_1` for this check. **Save both exports before closing the app.**

## Locate the three parts of a run

| What you need | Where to look on the Ubuntu preview | How to recognize it |
| --- | --- | --- |
| Strategy | **Explorer → strategies** | The file is `moving_average_threshold_strategy.py`. In **Run setup** the class is `MovingAverageThresholdStrategy`. |
| Imported minutes | **Data Manager → Data Inventory** | Expand **1 minute → LOCAL** and select `demo01.LOCAL`. |
| Results | The folder you selected in each save dialog | The trades CSV has execution times. The daily CSV has closing positions and balances. |

Keep your original CSV. Once imported, the bars stay available in **Data Manager**. Editing the CSV later leaves those bars unchanged.

## Try reopening without importing again

1. Follow [U07C · Save both tables](../reports/save_report.md) and keep your run settings. Save any open edits. Quit Workbench and reopen it under the same user account.
2. Choose **Quanta → Welcome → Import Market Data** to open **Data Manager**. Select `demo01.LOCAL` in **Data Inventory**. In **Historical Bars**, set both dates to **9 January 2026** and choose **View Bars**. If you matched **Source time zone** to **Data time zone** during import, expect 75 bars and a close of 108 at 09:59.
3. In **Run setup**, find the strategy class. Open the two saved files separately and check for one buy and a closing position of two.
4. To see the interactive report again, re-enter the [baseline settings](../one_fill.md#run-the-baseline), including the dates, multiplier and costs. Run the backtest. Compare the new daily `balance` of 999,939.786 with your saved baseline.

If only one check fails, investigate that part first. [U02A · Locate a missing strategy](../answers/empty_strategy_list.md) and [U02B · Locate stored bars](../answers/find_my_bars.md) cover different problems. Reimporting can replace existing prices. Check the inventory before doing so.

---

**Next → [Make a working copy](../strategy/strategy_copy.md)**

[All chapters](../README.md#all-chapters) · [U04 · Installation & Setup](../README.md#installation-and-setup) · [Start here](../README.md)

Related guides · [U04C · Check an upgrade](upgrade_check.md)
