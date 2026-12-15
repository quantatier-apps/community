# Getting Started

Use this community to find product information, follow updates, and get help with Quantatier products.

## Start with Quanta Workbench

Start with the [RB example](docs/workbench/examples/README.md). The first Community version supports offline research without a broker gateway. There is no public Workbench installer yet.

1. [Download the CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb2505_synthetic_1m.csv) and open it in a spreadsheet. Look for 32 groups of 60 one-minute bars.
2. If you have the desktop preview, [import the file and run two backtests](docs/workbench/examples/README.md#import-the-csv). Change only slippage and compare the ending balances.
3. For a spreadsheet-only exercise, [trace two buys](docs/workbench/check_a_backtest.md#daily-example) or [calculate the recovery period](docs/workbench/check_a_backtest.md#hourly-example) using the separate daily and hourly samples.

To try the desktop app, [request a Workbench invitation](docs/workbench/README.md#early-access).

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
- [Q&A](https://github.com/quantatier-apps/community/discussions/categories/q-a) is open for product and workflow questions.
- [Issues](https://github.com/quantatier-apps/community/issues/new/choose) is for specific problems and proposed improvements.

## If you get stuck

Read [Support](SUPPORT.md) for a short question and bug-report template. Include your product, version, operating system, and the steps that led to the problem.

Use English for public questions and contributions. Share only the information needed to explain the issue, with credentials and private data removed.

## Help improve the guides

Read [Contributing](CONTRIBUTING.md) to suggest a documentation correction, share a reproducible problem, or contribute to an existing discussion.

[Back to the community home](README.md)
