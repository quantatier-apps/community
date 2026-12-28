<sub>[Workbench Documentation](../README.md) / [U09 · Research Workflow](../README.md#research-workflow)</sub>

# U09A · Keep a research record you can use again

Pick a question before you touch the form. For this exercise, ask whether doubling a commission rate changes the execution or only the cost. Tomorrow you should be able to reconstruct the test from your files, even if the desktop opens on another strategy.

## Write the expected result first

Create a private folder for the study. Add a text file with the following headings. Replace the sample values when you use your own strategy. You can also start from the [blank run record](run_record.txt).

| Record | Example |
| --- | --- |
| Question | What changes when the rate rises from 0.0001 to 0.0002? |
| Prediction | Same execution. Commission increases by 0.214 and net P&L falls by 0.214. |
| Fixed input | Community 0.1.12, [U01A practice strategy](../one_fill.md#load-the-strategy), three-point threshold, `{}` |
| Prices | [demo01_LOCAL_1m.csv](../../data/demo01_LOCAL_1m.csv), 75 rows, 9 January 2026. Record **Source time zone** from the import form and **Data time zone** from Data Manager. |
| Baseline | `demo01.LOCAL`, 1 minute, same date at both ends, initial capital 1,000,000, multiplier 10, tick size 1, slippage 1 |
| Exception to investigate | Any change to execution time, direction, price or quantity |

## Keep inputs and outputs separate

Keep the exact input CSV and a copy of the strategy as used. If you lack permission to copy the data, record the authorized source, retrieval date, series, adjustments and version instead. Store the research folder outside the active **strategies** folder.

Create three empty folders, `a_baseline`, `b_fee` and `a_repeat`. Run the [U09B three tests](repeat_run.md). Save each run’s [U07C · Two exports](../reports/save_report.md) and its rate in the matching folder. Leave the prediction intact and add observations below it. Record an unsuccessful run too, with the setting and error that stopped it.

**Check yourself.** If you can find the original Python rule and tell which of two identical trade files belongs to the higher rate, your record is ready for a repeat run.

---

**Next → [Repeat the control](repeat_run.md)**

[All chapters](../README.md#all-chapters) · [U09 · Research Workflow](../README.md#research-workflow) · [Start here](../README.md)

Related guides · [U08C · Plot a fill](../charts/price_context.md)
