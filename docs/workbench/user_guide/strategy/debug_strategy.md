<sub>[Workbench Documentation](../README.md) / [Strategy Development](../README.md#strategy-development)</sub>

# U [Strategy Development] Troubleshoot a Strategy with No Fills

You expected a buy at 10:00 and **Trades** shows nothing. Before changing the rule, find the last step that worked. Use the [Practice run](../one_fill.md) as a reference.

## Check the current run

Open **Logs** before starting another run. Find the latest backtest for `demo01.LOCAL`. Read the messages in order and stop at the first mismatch. If the latest run failed, an earlier report may still be visible. Confirm **Backtest completed** for the current attempt before interpreting a zero fill count.

| What you see | What to check next |
| --- | --- |
| The class is missing or you see “Failed to load strategy module” | Check the filename and the line mentioned in the error. [Strategy list](../answers/empty_strategy_list.md) covers saving and loading the class. |
| “Backtest failed: no historical data.” | In **Historical Bars**, check the contract, interval and date. [Historical bars](../answers/find_my_bars.md) explains how to find the stored rows. |
| “Backtest stopped because of an exception” | Read the error and locate the referenced line in your strategy. Fix that error before interpreting any partial result. |
| “Backtest completed” with zero simulated fills | Check that the expected minutes were present, then inspect the condition below. |

## Reconstruct the decision

For 9 January 2026, check that the sample has 75 one-minute bars. In **Historical Bars**, find the 09:59 close of 108 and the next open of 107. Check that **Run setup** names the class you edited.

For this sample, the largest difference between a 15-minute close and the available average is four points. With a threshold of five, a completed run with no fills is expected. The [Four-point test](entry_check.md) should restore the fill in **ThresholdTrial**. Return to the original **MovingAverageThresholdStrategy** for the five-day example. In your own strategy, an order can also remain unfilled if the price never reaches its limit.

## Confirm the fix

Change one thing, reopen Workbench after a Python edit and repeat the same run. Record the first message or trade that changed. If you [request help](../../../../SUPPORT.md#workbench-preview), include the version, class name, expected result and a short redacted error excerpt. Keep credentials and private files local.

---

**Next → [Set the backtest range](../backtests/run_range.md)**

[All chapters](../README.md#all-chapters) · [Strategy Development](../README.md#strategy-development) · [Start here](../README.md)

Related guides · [Test the threshold](entry_check.md)

Related reading · [Moving Average Direction and Historical Data Requirements](https://github.com/quantatier-apps/community/discussions/28) · [Managing Pending Orders and Preventing Duplicate Entries](https://github.com/quantatier-apps/community/discussions/30)
