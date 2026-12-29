<sub>[Workbench Documentation](../README.md) / [Backtesting](../README.md#running-backtests)</sub>

# U [Backtesting] Verify the Settings Used in a Completed Backtest

Which strategy and settings produced the report on screen? Check the completed run before relying on the form you see now.

## Separate the rule from the form

Select the class in **Backtest Manager** before entering **Strategy parameters (JSON)**. Selecting a different class can load different defaults.

| Where the setting lives | What to do |
| --- | --- |
| A literal in your strategy | The three-point threshold is in the [first backtest strategy file](../one_fill.md#load-the-strategy). Leave the JSON at `{}`. Follow [Test the threshold](../strategy/entry_check.md) for a separate version. |
| A parameter offered by your selected class | Use the displayed key and value type. For a class that offers an integer window, keep the number unquoted. |
| An assumption about the simulation | Enter the commission, slippage, multiplier, tick size and capital in their own fields. |

A class that actually offers both moving average windows could accept `{"fast_window": 10, "slow_window": 20}`. The [separate moving average exercise](../README.md#compare-moving-average-settings) requires that class. Leave these keys out of the [first backtest](../one_fill.md) example.

## Check the completed report

1. Save any result you still need. For the [first backtest baseline](../one_fill.md#run-the-baseline), select **MovingAverageThresholdStrategy**, `demo01.LOCAL`, 1 minute and 9 January 2026 for both dates. Use a commission rate of `0.0001` and slippage of `1`. For your own data use the instrument, interval and dates you verified in [the market data import guide](../data_to_bars.md).
2. Choose **Run Backtest**. Look for a new **Backtest completed** message in **Logs**. If the run fails, stop here. Editing the form or choosing **Backtest With These Bars** can leave the last report visible.
3. Expand **Run assumptions and metric definitions**. Compare the contract, dates and cost assumptions with the ones you recorded. Keep the exact strategy file with the run, since the three-point rule cannot be reconstructed from `{}`.
4. For the practice baseline, check **Trades** for one buy at 107. Confirm one daily row, a closing position of two and net P&L of −60.214 in the daily CSV. A matching fill can still carry a different cost. For your own study, compare the first fill and daily results with your recorded inputs.

If you see five dates, check for the five-day `demo05` exercise. If you see a completed replay with zero fills, check whether the selected copy still uses the five-point rule. [Investigate a missing fill](../strategy/debug_strategy.md) covers the remaining checks.

---

**Next → [Check the one-day example](../reports/reconcile_fill.md)**

[All chapters](../README.md#all-chapters) · [Backtesting](../README.md#running-backtests) · [Start here](../README.md)

Related guides · [Enter trading costs](cost_inputs.md)
