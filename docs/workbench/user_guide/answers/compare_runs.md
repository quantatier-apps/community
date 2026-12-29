<sub>[Workbench Documentation](../README.md) / [Troubleshooting](../README.md#workbench-answers)</sub>

<a id="why-did-my-backtest-change"></a>

# U [Troubleshooting] Identify Differences Between Backtest Results

**Compare the trades first.** Two runs can finish with different balances even when every execution matches. Keep a copy of both runs before trying to explain the difference.

## Start with one baseline

Use the [first backtest baseline](../one_fill.md#run-the-baseline) on `demo01.LOCAL` for 9 January 2026. Keep the original three-point rule and start with slippage of 1. Save the [trade and daily exports](../reports/save_report.md) in `slippage_1`. Record your inputs. For each comparison, wait for a fresh **Backtest completed** message in **Logs**, then check **Run assumptions and metric definitions** in the report.

## Change one thing at a time

| Run | Entry threshold | Slippage | First fill | Net P&L |
| --- | ---: | ---: | --- | ---: |
| Baseline | 3 | 1 | 10:00, buy 2 at 107 | −60.214 |
| [Cost change](../one_fill.md#keep-the-evidence-and-change-one-number) | 3 | 2 | 10:00, buy 2 at 107 | −80.214 |
| [Rule change](../strategy/entry_check.md) | 5 | 1 | None | 0 |

**Same execution, different costs.** Run the original strategy with slippage of 2. The extra price unit costs 1 × 2 contracts × 10 per point = 20. Compare both trade rows, then find the extra charge in the daily export.

**Different execution.** Restore slippage to 1 and use [a working copy](../strategy/strategy_copy.md) with a five-point rule. The largest difference in the file is four. Confirm the replay completed and the daily row has zero fills. On 0.1.12 the trade download is hidden in this case.

<details>
<summary>Compare the earlier example across the lunch break</summary>

The [historical example](../first_backtest.md) used a different series in Shanghai time on 2 January 2018. Matching historical data is needed to replay it. With a threshold of three and slippage of one, the fill was at 13:30 at 3856 and net P&L was −205.59. Raising slippage to two gave −225.59. With slippage restored to one, [the fill verification example](https://github.com/quantatier-apps/community/discussions/27) lowered the threshold to two. The fill moved to 11:15 at 3812.6708, with net P&L of +661.08.

</details>

## Try the same checks on your own runs

1. If the time, side, size or price differs, find the first differing fill. Check the input rows and the rule that placed the order.
2. If the fills match, compare `start_pos`, `close_price`, `commission` and `slippage` in each exported daily CSV. Check the multiplier in the report’s run assumptions.
3. If you only have a summary, save the detailed files on the next run. A final balance alone cannot establish the cause.

One day can reveal how a rule behaves. It is too little evidence to choose a threshold for future use.

---

**Next → [Check the position in the one-day example](../reports/reconcile_fill.md)**

[All chapters](../README.md#all-chapters) · [Troubleshooting](../README.md#workbench-answers) · [Start here](../README.md)

Related guides · [Locate imported bars](find_my_bars.md) · [How costs are calculated](https://github.com/quantatier-apps/community/discussions/22)
