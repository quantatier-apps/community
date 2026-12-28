<sub>[Workbench Documentation](../README.md) / [U09 · Research Workflow](../README.md#research-workflow)</sub>

# U09B · Run a control before and after a change

Two reports differ after you change a fee. Could the original result also have changed on its own? Run the original setup a second time after the experiment. This gives you a check on whether you restored the starting conditions.

## Make three runs

Use [U09A · Prepare the run record](run_record.md) and [U06B · Enter the practice costs](../backtests/cost_inputs.md). Choose the original `MovingAverageThresholdStrategy` on `demo01.LOCAL`. Keep 9 January 2026 and slippage 1 throughout. Save each result before proceeding.

| Folder | Commission rate | What to do |
| --- | ---: | --- |
| `a_baseline` | 0.0001 | Save the reference run. |
| `b_fee` | 0.0002 | Edit only the rate. |
| `a_repeat` | 0.0001 | Restore the original rate and run again. |

## Compare the two A runs first

Open the two A trade exports side by side. Compare `contract`, `datetime` including the UTC offset, `direction`, `offset` (opening or closing), `price` and `volume` on every row. Compare each daily closing position, commission, slippage, net P&L and balance using the CSV precision.

Both A runs should show a buy of two at 107 and a closing balance of **999,939.786**. If they differ, record the first mismatched field. Check the strategy copy, imported minutes and selected dates before interpreting B. A matching final balance alone cannot rule out different trades.

## Explain B in one sentence

If both controls agree, check B. Its closing balance should be **999,939.572**. Compare its commission with the baseline. Write down what changed and what stayed fixed.

> On these 75 invented minutes, the same two contracts traded at 107. The extra 0.214 of commission accounts for the entire difference.

A strategy that uses costs in its entry rule can behave differently. Limit your conclusion to the strategy and input you tested.

---

**Next → [Try a five-day check with a second reader](research_review.md)**

[All chapters](../README.md#all-chapters) · [U09 · Research Workflow](../README.md#research-workflow) · [Start here](../README.md)

Related guides · [U09A · Record the test](run_record.md)
