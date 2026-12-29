<sub>[Workbench Documentation](../README.md) / [Backtesting](../README.md#running-backtests)</sub>

# U [Backtesting] Configure Commission, Slippage and Contract Settings

Suppose your fee assumption is 0.01% of the value traded. What should you type into **Commission rate**? Check it on one buy where you already know the price and quantity.

## Match each field to its unit

If you just ran five days, save those exports and switch back to `demo01.LOCAL`. Run the [75-minute baseline](../one_fill.md#run-the-baseline). Keep the original strategy and 9 January 2026 for both dates. The following values are practice assumptions.

| Field | Entry | How to read it |
| --- | ---: | --- |
| Commission rate | 0.0001 | Divide 0.01 by 100 to convert the percentage to a decimal. |
| Slippage | 1 | One price unit per contract on this fill. |
| Tick size | 1 | The price increment used for the order limit. |
| Contract multiplier | 10 | A one-point move is worth 10 per contract. |
| Initial capital | 1000000 | The account value before the first day. |

If your own assumption is two ticks of slippage and a tick is 0.25, enter `0.5` price units. Keep the practice settings above for the following check.

## Predict the commission before changing it

The buy is two contracts at 107. Traded value is 107 × 2 × 10 = 2,140. Charging 0.0001 gives **0.214**. The two contracts remain open, so the sample has no exit commission.

1. Save the baseline trades and daily results. Find `turnover`, `commission`, `slippage` and `net_pnl` in the daily file.
2. Leave the strategy and all other fields unchanged. Enter `0.0002` in **Commission rate**. Run again and save to another folder.
3. Check the trades first. Both buys should have the same time, price and quantity.

| Rate | Commission | Slippage cost | Net P&L |
| ---: | ---: | ---: | ---: |
| 0.0001 | 0.214 | 20 | −60.214 |
| 0.0002 | 0.428 | 20 | −60.428 |

Use the export to compare decimal places hidden by the display. A charge of 21.4 in the first run suggests you entered `0.01`, which means 1%. Restore `0.0001` and run again before checking the baseline report.

---

**Next → [Verify the settings used for the run](run_checks.md)**

[All chapters](../README.md#all-chapters) · [Backtesting](../README.md#running-backtests) · [Start here](../README.md)

Related guides · [Set the date range](run_range.md)

Related reading · [Tick Size, Tick Value and Contract Multiplier](https://github.com/quantatier-apps/community/discussions/21) · [Commission and Slippage Calculation](https://github.com/quantatier-apps/community/discussions/22)
