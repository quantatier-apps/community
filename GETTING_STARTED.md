<sub>[Home](README.md) · [How Workbench Works](docs/workbench/README.md#how-workbench-works) · [User Guides](docs/workbench/user_guide/README.md) · [Technical Articles](docs/workbench/engineering/README.md)</sub>

# Getting Started

[Workbench](#start-with-quanta-workbench) · [Darwin](#start-with-darwin) · [Cloud](#cloud-guides) · [Get help](#if-you-get-stuck)

## Start with Quanta Workbench

**[Run your first backtest](docs/workbench/user_guide/one_fill.md)** includes a Python strategy and 75 fictional prices. The exercise needs no data account.

1. [Request an invitation](docs/workbench/README.md#early-access) or [install the Ubuntu preview](docs/workbench/user_guide/setup/install_community.md) if you have one.
2. [Save the example files](docs/workbench/user_guide/one_fill.md#prepare-the-example) and [load the strategy](docs/workbench/user_guide/one_fill.md#load-the-strategy).
3. [Import the minute bars](docs/workbench/user_guide/one_fill.md#check-the-data-before-running), [run one day](docs/workbench/user_guide/one_fill.md#run-the-baseline) and [check the trade](docs/workbench/user_guide/one_fill.md#explain-the-fill).
4. [Save the two tables and change slippage](docs/workbench/user_guide/one_fill.md#keep-the-evidence-and-change-one-number).

Next, [run five days](docs/workbench/user_guide/backtests/run_range.md#five-days), [check your own CSV](docs/workbench/user_guide/data_to_bars.md) or [choose a free data source](docs/workbench/user_guide/provider_setup.md).

[Troubleshooting](docs/workbench/user_guide/README.md#workbench-answers) · [Workbench overview](docs/workbench/README.md) · [Technical Articles](docs/workbench/engineering/README.md)

## Start with Darwin

### Default research setup

Start with **Backtest** for historical strategy research and **Data Manager** for the local market data used in that research. Follow the installation instructions supplied with your Darwin distribution to prepare these apps.

| App | Guide |
| --- | --- |
| [Backtest](docs/darwin/local-backtesting.md) | Configure historical backtests, optimize supported strategy parameters, and review results. |
| [Data Manager](docs/darwin/data-manager.md) | Inspect local historical data, exchange supported CSV files, and download history through configured data services. |

### Backtest Pro

[Backtest Pro](docs/darwin/cta-backtester-plus.md) executes Cloud-submitted backtest tasks on Darwin, saves their results, and returns status and reports to Cloud. Its guide explains authorization, the Cloud connection, strategy preparation, and local historical data requirements.

### Prepare your first workflow

1. Follow the installation and setup instructions supplied with your Darwin distribution.
2. Check the product version and the instructions for the feature you want to use.
3. Prepare the strategy, historical data, or supported data connection required by that feature.
4. Run a small example using data you are permitted to use.
5. Review the available results and logs before moving to a larger workflow.

Product access and supported platforms are described in the instructions accompanying your distribution.

## Cloud guides

| Guide | What it covers |
| --- | --- |
| [Strategy Workspace](docs/cloud/strategy-workspace.md) | Preparing strategy drafts, versions, and parameters. |
| [Tasks & Results](docs/cloud/tasks-and-results.md) | Following task execution and reviewing returned reports. |

## Find the right community area

- [Announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) contains official user-facing product updates, fixes, compatibility notes, and availability information.
- [Engineering](https://github.com/quantatier-apps/community/discussions/categories/engineering) contains maintainer-written series on quantitative systems and engineering. Readers can comment and reply.
- Use [Issues](https://github.com/quantatier-apps/community/issues/new/choose) for product questions, problems, feature requests and documentation feedback.

## If you get stuck

Open a [Problem Report](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml) and describe where you got stuck. If something failed, see [Support](SUPPORT.md) for the details that help us reproduce it.

Use English for public questions and contributions. Share only the information needed to explain the issue, with credentials and private data removed.

## Help improve the guides

Read [Contributing](CONTRIBUTING.md) to suggest a documentation correction, share a reproducible problem, or contribute to an existing discussion.

[Back to the community home](README.md)
