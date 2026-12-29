<sub>[Home](README.md) / [Workbench documentation](docs/README.md) / Getting started</sub>

# Get started with Quanta Workbench

Follow one simulated purchase from the price file to the daily report. The example includes a Python strategy and 75 synthetic one-minute bars. You can do it without writing code or opening a market data account.

<a id="start-with-quanta-workbench"></a>

## Choose where to begin

| What you have | Next step |
| --- | --- |
| A browser | [Check the trade by hand](docs/workbench/user_guide/one_fill.md#explain-the-fill). See why the strategy buys at 107 when its limit is 108. |
| Ubuntu 22.04 LTS on amd64 | [Request a free Community invitation](docs/workbench/README.md#early-access). The desktop installer is available by invitation only. |
| The Community installer | [Install the package in Terminal](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal), then open Workbench. |
| An open workspace | [Get the sample strategy and prices](docs/workbench/user_guide/one_fill.md#prepare-the-example). |

## Run your first backtest

Follow the [step-by-step guide](docs/workbench/user_guide/one_fill.md) in Workbench. Use these checks to see whether your run matches the example.

| Step | What you should see |
| --- | --- |
| [Load the strategy](docs/workbench/user_guide/one_fill.md#load-the-strategy) | The sample strategy appears in the strategy list. |
| [Import the price file](docs/workbench/user_guide/one_fill.md#check-the-data-before-running) | Data Manager shows 75 one-minute bars for `demo01.LOCAL` on 9 January 2026. |
| [Run the backtest](docs/workbench/user_guide/one_fill.md#run-the-baseline) | Trades shows one buy of two contracts at 107 at 10:00. |
| [Export the results](docs/workbench/user_guide/one_fill.md#keep-the-evidence-and-change-one-number) | The daily CSV shows a closing position of 2 and net P&L of −60.214. |

**Try one change.** Keep the first run's files. Increase slippage from 1 to 2 and run the same test again. [Compare both results](docs/workbench/README.md#same-fill-different-costs). The trade stays the same, while costs rise by 20.

## What to try next

- [Run five days](docs/workbench/user_guide/backtests/run_range.md#five-days) and [find the drawdown](docs/workbench/user_guide/charts/drawdown_path.md).
- [Choose a longer practice file](DOWNLOADS.md#workbench), [check your own CSV](docs/workbench/user_guide/data_to_bars.md) or [choose a data source](docs/workbench/user_guide/provider_setup.md).
- [Reproduce the baseline backtest](docs/workbench/README.md#reproducing-a-backtest) and check the trade and daily P&L.

## If you get stuck

[Check common problems](docs/workbench/user_guide/README.md#workbench-answers) or [ask a question in Issues](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml). Mention your version and the first step that differed. [Support](SUPPORT.md) explains what you can share safely.

[User Guides](https://github.com/quantatier-apps/community/discussions/1) · [Technical Articles](https://github.com/quantatier-apps/community/discussions/11) · [Product News & Updates](https://github.com/quantatier-apps/community/discussions/31)
