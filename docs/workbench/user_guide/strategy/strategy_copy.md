<sub>[Workbench Documentation](../README.md) / [U05 · Strategy Development](../README.md#strategy-development)</sub>

# U05A · Make a working copy of a strategy

Before changing a trading rule, give the experiment its own place in **Run setup**. You should be able to select either version and reproduce the same first fill.

Use the 75 invented minutes from [U01A · Your first backtest](../one_fill.md). Save the original results before you start. [U01A includes the complete strategy](../one_fill.md#load-the-strategy) if you need a fresh copy.

## Give the copy two names

1. In **Explorer**, open `moving_average_threshold_strategy.py`. Find the line containing `class MovingAverageThresholdStrategy(CtaTemplate):`.
2. Press **Ctrl+Shift+S** for **Save As**. In the same **strategies** folder, save a new file called `threshold_trial.py`. If that name is taken, choose an unused name. Check the editor tab before typing.
3. In the new file, replace only `MovingAverageThresholdStrategy` with `ThresholdTrial` on the class line. Keep the three-point rule unchanged. Save, quit Workbench and reopen it.

| Where to look | Original | Experiment |
| --- | --- | --- |
| Explorer | `moving_average_threshold_strategy.py` | `threshold_trial.py` |
| Run setup → Strategy | `MovingAverageThresholdStrategy` | `ThresholdTrial` |

A new filename alone can leave two files declaring the same class. If you see only one choice, check the class lines in both files and [U02A · Review the loading checks](../answers/empty_strategy_list.md).

## Confirm the copy behaves the same way

Choose **Quanta → Welcome → Run a Backtest**. Select **ThresholdTrial** and keep that class selected. Copy only the other [U01A baseline fields](../one_fill.md#run-the-baseline), including `demo01.LOCAL`, both dates set to 9 January 2026, slippage of 1 and `{}` for parameters. Run the test and open **Trades**.

Expect one opening buy of two contracts at 107 at 10:00. Save the experiment’s results separately. If the fill differs from the original, compare the two files and the run settings before editing the rule.

---

**Next → [Test the entry threshold](entry_check.md)**

[All chapters](../README.md#all-chapters) · [U05 · Strategy Development](../README.md#strategy-development) · [Start here](../README.md)

Related guides · [U01A · Check the baseline](../one_fill.md)
