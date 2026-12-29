<sub>[Workbench Documentation](../README.md) / [Research Workflow](../README.md#research-workflow)</sub>

# U [Research Workflow] Prepare a Backtest for Independent Reproduction

Can a second reader recover the same result without watching you operate Workbench? Use this exercise to find out which details your own records leave implicit. You can also try it yourself after closing the original workspace.

## Give the reader the inputs

Send the reader the following instructions with a copy of the [blank run record](run_record.txt). Include your Workbench version, **Source time zone** from the import form and **Data time zone** from Data Manager. Keep your results separate until the reader has recorded theirs.

1. Use Community 0.1.12 and the [complete strategy from the first backtest](../one_fill.md#load-the-strategy). Keep the original three-point rule and `{}` for parameters.
2. Import [the 375 invented bars](../../data/demo05_LOCAL_1m.csv) as `demo05.LOCAL` at one minute. Match the file clock to **Data time zone**. Use the [five-day backtest settings](../backtests/run_range.md#five-days).
3. Run 12–15 January 2026. [Export trades and daily results](../reports/save_report.md) to `four_days`. Change only **To** to 16 January, run again and save both tables in `five_days`.
4. Record the first execution, the first four daily balances and the recovery status in each run. Note any step that needed help.

## Agree on the checks

<details>
<summary>Compare the results after the reader finishes</summary>

| Question for the reader | What to compare afterward |
| --- | --- |
| Which order filled? | Monday at 10:00, a buy of two at 107, in both runs |
| Do the overlapping days match? | Compare all four dates, positions, costs and daily balances in order. |
| Did the extra day change the earlier decline? | Tuesday is the peak before Wednesday’s decline. Thursday is still 120 below it. Friday recovers the loss and sets a new high, 40 above Tuesday. |

If the reader needed a hint, add it to the instructions. If the figures differ, mark the first date and field and keep both files. [Check the recovery](../charts/drawdown_path.md) shows the reference rows.

</details>

## Record what the check establishes

Write down who repeated the run, which inputs they used, what matched and what remains unexplained. A matching result checks this procedure. The example uses invented prices and says nothing about future performance. For a private study, share only materials you have permission to distribute.

---

**You’ve reached the end of the research workflow.**

[All chapters](../README.md#all-chapters) · [Research Workflow](../README.md#research-workflow) · [Start here](../README.md)

Related guides · [Repeat a control](repeat_run.md)
