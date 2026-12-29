<sub>[GitHub](README.md) · **Getting Started** · [Showcase](https://quantatier-apps.github.io/qtstrategy-showcase/)　|　[Documentation](docs/README.md)　·　English · [简体中文](GETTING_STARTED_zh.md)</sub>

# Get started with Quanta Workbench

Run a sample Python strategy on 75 synthetic one-minute bars and verify one simulated trade in the daily report. You can follow along without writing code or opening a market data account.

[Request an invitation](#early-access) · [Install Community](docs/workbench/user_guide/setup/install_community.md) · [Run your first backtest](#run-your-first-backtest)

<details>
<summary>View the five steps in one diagram</summary>

[![Five steps to a repeatable backtest. Check the prices, load a strategy, simulate trades, read the report and repeat the test.](docs/workbench/getting_started_steps.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/getting_started_steps.png)

<sub>[View the full diagram](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/getting_started_steps.png) · [See the worked example](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/community_research.png)</sub>

</details>

<a id="start-with-quanta-workbench"></a>
<a id="early-access"></a>

## Choose where to begin

Community 0.1.12 is an invitation-only preview for Ubuntu 22.04 LTS on amd64. There is no public installer.

| What you have | Next step |
| --- | --- |
| A browser | [Check the trade by hand](docs/workbench/user_guide/one_fill.md#explain-the-fill) before installing anything. |
| An Ubuntu computer | [Request free access](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access). Include your operating system and one research question. |
| <a id="install-community"></a>The Community installer | [Install the .deb in Terminal](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal), then open Workbench. |
| An open workspace | [Get the sample strategy and prices](docs/workbench/user_guide/one_fill.md#prepare-the-example). |

<details>
<summary>How to verify an invitation</summary>

Keep account details, private strategies and market data out of your email. Only you should use your invitation and download link. You can share the [public guide](docs/workbench/user_guide/README.md).

If you receive an unexpected installer, [verify the invitation](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [published checksums](docs/workbench/SHA256SUMS) cover public materials only.

[![Community invitation](docs/workbench/early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

</details>

## Run your first backtest

[Get the sample files](docs/workbench/user_guide/one_fill.md#prepare-the-example) and use the [step-by-step guide](docs/workbench/user_guide/one_fill.md) for the exact settings. If `demo01.LOCAL` already appears in **Data Inventory**, check the existing bars first. Importing replaces matching bars.

| Step | What to check |
| --- | --- |
| 1 · [Check the prices](docs/workbench/user_guide/one_fill.md#check-the-data-before-running) | In **Data Manager**, verify 75 one-minute bars for `demo01.LOCAL` on 9 January 2026. |
| 2 · [Load the strategy](docs/workbench/user_guide/one_fill.md#load-the-strategy) | Put the reviewed Python file in **strategies**. Reopen Workbench and select **MovingAverageThresholdStrategy**. |
| 3 · [Run the backtest](docs/workbench/user_guide/one_fill.md#run-the-baseline) | Use slippage 1. In **Trades**, find a single buy of two contracts at 107 at 10:00. |
| 4 · [Check and export results](docs/workbench/user_guide/reports/save_report.md#save-each-table-separately) | Net P&L is **−60.21** on screen and **−60.214** in the daily CSV. Save **Trades** and **Daily results** before running again. |
| 5 · [Repeat the baseline](docs/workbench/user_guide/answers/compare_runs.md#start-with-one-baseline) | Use the same data and settings. Check that the trade and daily P&L match the first run. |

Keep the original data, strategy and [run settings](docs/workbench/user_guide/research/run_record.md) with your exports. The CSV files alone cannot reopen the interactive report.

## What to try next

- [Change only slippage and compare the two reports](docs/workbench/user_guide/one_fill.md#keep-the-evidence-and-change-one-number).
- [Run five days](docs/workbench/user_guide/backtests/run_range.md#five-days) and [find the drawdown](docs/workbench/user_guide/charts/drawdown_path.md).
- [Choose a longer practice file](DOWNLOADS.md#workbench), [check your own CSV](docs/workbench/user_guide/data_to_bars.md) or [choose a data source](docs/workbench/user_guide/provider_setup.md).

## If you get stuck

[Check common problems](docs/workbench/user_guide/README.md#workbench-answers) or [ask a question in Issues](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml). Mention your version and the first step that differed. [Support](SUPPORT.md) explains what you can share safely.

[User Guides](https://github.com/quantatier-apps/community/discussions/1) · [Technical Articles](https://github.com/quantatier-apps/community/discussions/11) · [Product News & Updates](https://github.com/quantatier-apps/community/discussions/31)
