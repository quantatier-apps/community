<sub>[Workbench Documentation](../README.md) / [Strategy Development](../README.md#strategy-development)</sub>

# U [Strategy Development] Test Entry Conditions at the Threshold

Does “at least four points” include a difference of exactly four? Use a price series where you can predict both outcomes before you run the strategy.

Start with [Make a working copy](strategy_copy.md) and the [75-minute practice file](../../data/demo01_LOCAL_1m.csv). Use `ThresholdTrial` for both runs. Keep the original strategy at three points.

## Find the boundary in the CSV

In the original CSV, the 09:29 and 09:59 rows close at 100 and 108. They finish the first two half hours, so their average is 104. The 09:59 row also finishes a 15-minute bar at 108, exactly four points above that average. Only then does the 10:00 row open at 107. The 10:14 close is 105, just one point above 104.

## Change one number per run

In `threshold_trial.py`, find `if bar.close_price - average >= 3:` inside `on_15min_bar`. This example sets the threshold in Python. Leave **Strategy parameters (JSON)** at `{}`.

1. Replace `3` with `5`. Save, quit and reopen Workbench. Keep **ThresholdTrial** selected. Use the other [baseline settings from the first backtest](../one_fill.md#run-the-baseline), including slippage of 1 and `{}` for parameters. Choose **Run Backtest**.
2. Check **Logs** for a completed replay. Open **Trades** and save **Daily results** before the next run.
3. Replace `5` with `4`, keeping `>=`. Save, quit and reopen. Select **ThresholdTrial** again and repeat the run with the same data and settings.

| Threshold | Expected result in Trades | Closing position |
| --- | --- | ---: |
| 5 | No trades in this backtest. | 0 |
| 4 | One opening buy at 10:00, quantity 2, price 107 | 2 |

In Community 0.1.12, **Download trades** is hidden when there are no fills. The daily row still lets you check that the position stayed flat.

If four also gives no fills, look closely at the comparison. With `>`, a difference of four fails the test. With `>=`, it passes. This exercise checks what the rule means on a known input.

---

**Next → [Investigate a missing fill](debug_strategy.md)**

[All chapters](../README.md#all-chapters) · [Strategy Development](../README.md#strategy-development) · [Start here](../README.md)

Related guides · [Make a copy](strategy_copy.md)

Related reading · [Calculating Moving Averages from 30-Minute Bars](https://github.com/quantatier-apps/community/discussions/25) · [Backtesting a Multi-Timeframe Entry Strategy](https://github.com/quantatier-apps/community/discussions/26)
