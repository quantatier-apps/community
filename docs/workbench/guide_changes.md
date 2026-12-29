<sub>[Home](../../README.md) / [Workbench](README.md) / [User Guides](user_guide/README.md)</sub>

# Community guide changes

## 29 December 2026

- [Practice CSVs](data/README.md#choose-a-practice-file) now use **LOCAL**. The one-day and five-day prices and results are unchanged. A new [1,000-session exercise](user_guide/backtests/run_range.md#long-run) includes 400,000 independently generated minute bars.
- [Check your data](user_guide/data_to_bars.md) and [Find your bars](user_guide/answers/find_my_bars.md) show how to tell a CSV preview from an import and check a saved bar in Data Manager.
- [Datafeed and API keys](user_guide/datafeed_settings.md) explains where to use Alpaca and Massive credentials and how to import the resulting CSV in Community 0.1.12.
- [Reopen a study](user_guide/setup/workspace_files.md) shows how to reuse data without importing it again. The [research record](user_guide/research/run_record.txt) now uses the time zone labels shown in Workbench.

## 27 December 2026

[First backtest](user_guide/one_fill.md) now includes the full practice strategy alongside the 75-bar CSV. [First launch](user_guide/setup/install_community.md) shows the folder trust prompt. [Five days](user_guide/backtests/run_range.md) shows how to identify the completed run and find closing prices in the daily export.

The [guide index](user_guide/README.md) now groups the next steps by task. Start with a one-day fill or a five-day drawdown. The [CSV guide](user_guide/data_to_bars.md) covers your own file, and [two free data examples](user_guide/provider_setup.md) use external accounts. The historical comparison remains optional.

[Installation & Setup](user_guide/README.md#installation-and-setup) through [Research Workflow](user_guide/README.md#research-workflow) add 18 tasks. Run [A five-day example](user_guide/backtests/run_range.md#five-days) with invented prices, compare the [Two report charts](user_guide/charts/drawdown_path.md) and save a [Research record](user_guide/research/run_record.md). The desktop version and access requirements stay the same.

[U · User Guides](user_guide/README.md) and [T · Technical Articles](engineering/README.md) group articles by topic. Links open the guides, GitHub discussions or reference pages.

## 26 December 2026

**First-use instructions for the 0.1.12 Ubuntu desktop preview.** This is a documentation update. Access remains by invitation.

- [Troubleshooting](user_guide/README.md#workbench-answers) covers the empty strategy list, missing prices and differences between runs.
- [T · Technical Articles](engineering/README.md) collects ten existing articles in their original series, with the reference notes alongside them.
- Start from an empty strategy list. Save the existing public example and check a simulated fill on [75 invented minute bars](user_guide/one_fill.md). Change slippage and reconcile the two exports.
- Follow [A second example](user_guide/first_backtest.md) across a break in a historical series. The three-setting moving average exercise requires a separate strategy file.
- [Check storage and timestamps](user_guide/data_to_bars.md) before a backtest. Use a local CSV on 0.1.12. The two provider pages describe previews.
- The [checksums](SHA256SUMS) cover these materials. No installer is included.

If an instruction differs from your build, [report the version, step and expected result](../../SUPPORT.md#workbench-preview).
