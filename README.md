<div align="center">

<h1><img src="./assets/quantatier-header-q-corner-v1.1r2.png" width="42" alt="">Quantatier</h1>

Tools for quantitative research and strategy workflows

<a href="docs/workbench/README.md"><img src="./assets/quantatier_badge_workbench.png" width="94" height="26" alt="Workbench"></a>&#8201;&#8201;<a href="#darwin"><img src="./assets/quantatier-badge-darwin-compact.png" width="66" height="26" alt="Darwin"></a>&#8201;&#8201;<a href="#cloud"><img src="./assets/quantatier-badge-cloud-compact.png" width="62" height="26" alt="Cloud"></a>&#8201;&#8201;<a href="https://github.com/quantatier-apps/community/discussions"><img src="./assets/quantatier-badge-community-compact.png" width="96" height="26" alt="Community"></a>

<sub><a href="docs/workbench/user_guide/README.md">Workbench Documentation</a>&#8201;·&#8201;<a href="DOWNLOADS.md">Downloads</a>&#8201;·&#8201;<a href="https://github.com/quantatier-apps/community/discussions/categories/announcements">Updates</a>&#8201;·&#8201;<a href="https://github.com/quantatier-apps/community/issues/new/choose">Report&#160;an&#160;Issue</a></sub>

</div>

---

## [Quanta Workbench Community](docs/workbench/README.md)

Test a trading idea on your desktop and check how each simulated trade affects your results.

<a id="community-guides"></a>

### [Workbench Documentation](docs/workbench/user_guide/README.md)

**[Start here](docs/workbench/user_guide/README.md#start-here)** · [Install Community](docs/workbench/user_guide/setup/install_community.md) → [Run your first backtest](docs/workbench/user_guide/one_fill.md) → [Check the exports](docs/workbench/user_guide/reports/save_report.md) → [Verify the position](docs/workbench/user_guide/reports/reconcile_fill.md)

The Ubuntu preview is available [by invitation](docs/workbench/README.md#early-access). The first exercise includes a ready-to-use Python strategy and 75 fictional one-minute bars.

- **[U01 · Getting Started](docs/workbench/user_guide/README.md#getting-started)**
    - [U01A · Your first backtest with 75 one-minute bars](docs/workbench/user_guide/one_fill.md)
    - [U01B · Check your data before the first backtest](docs/workbench/user_guide/data_to_bars.md)
    - [U01C · Trace a simulated fill across a trading break](docs/workbench/user_guide/first_backtest.md)
- **[U02 · Workbench Answers](docs/workbench/user_guide/README.md#workbench-answers)**
    - [U02A · Why is my strategy list empty?](docs/workbench/user_guide/answers/empty_strategy_list.md)
    - [U02B · I opened my CSV. Where are the rest of my bars?](docs/workbench/user_guide/answers/find_my_bars.md)
    - [U02C · Why did my backtest change?](docs/workbench/user_guide/answers/compare_runs.md)
- **[U03 · Market Data](docs/workbench/user_guide/README.md#market-data)**
    - [U03A · Download daily stock bars from Massive](docs/workbench/user_guide/massive.md)
    - [U03B · Download one-minute stock bars from Alpaca](docs/workbench/user_guide/alpaca.md)
- **[U04 · Installation & Setup](docs/workbench/user_guide/README.md#installation-and-setup)**
    - [U04A · Install Community and open your first workspace](docs/workbench/user_guide/setup/install_community.md)
    - [U04B · Find your strategy, market data and results after reopening](docs/workbench/user_guide/setup/workspace_files.md)
    - [U04C · Check your work before and after an upgrade](docs/workbench/user_guide/setup/upgrade_check.md)
- **[U05 · Strategy Development](docs/workbench/user_guide/README.md#strategy-development)**
    - [U05A · Make a working copy of a strategy](docs/workbench/user_guide/strategy/strategy_copy.md)
    - [U05B · Test an entry rule at the exact threshold](docs/workbench/user_guide/strategy/entry_check.md)
    - [U05C · Find out why a strategy produced no fills](docs/workbench/user_guide/strategy/debug_strategy.md)
- **[U06 · Running Backtests](docs/workbench/user_guide/README.md#running-backtests)**
    - [U06A · Set the contract, bar interval and test dates](docs/workbench/user_guide/backtests/run_range.md)
    - [U06B · Enter trading costs in the right units](docs/workbench/user_guide/backtests/cost_inputs.md)
    - [U06C · Verify the settings that actually ran](docs/workbench/user_guide/backtests/run_checks.md)
- **[U07 · Reading Reports](docs/workbench/user_guide/README.md#reading-reports)**
    - [U07A · Match a simulated fill to the closing position](docs/workbench/user_guide/reports/reconcile_fill.md)
    - [U07B · Check net return and maximum drawdown](docs/workbench/user_guide/reports/read_metrics.md)
    - [U07C · Save trades, daily results and run assumptions](docs/workbench/user_guide/reports/save_report.md)
- **[U08 · Charts & Visualization](docs/workbench/user_guide/README.md#charts-and-visualization)**
    - [U08A · Trace a drop in equity to a day with no fills](docs/workbench/user_guide/charts/equity_curve.md)
    - [U08B · Check whether a drawdown has recovered](docs/workbench/user_guide/charts/drawdown_path.md)
    - [U08C · Plot a simulated fill against minute prices](docs/workbench/user_guide/charts/price_context.md)
- **[U09 · Research Workflow](docs/workbench/user_guide/README.md#research-workflow)**
    - [U09A · Keep a research record you can use again](docs/workbench/user_guide/research/run_record.md)
    - [U09B · Run a control before and after a change](docs/workbench/user_guide/research/repeat_run.md)
    - [U09C · Ask someone else to reproduce one result](docs/workbench/user_guide/research/research_review.md)

[Technical articles](docs/workbench/engineering/README.md) · [Get help](SUPPORT.md#workbench-preview) · [Back to the guide index](#workbench-documentation)

[![Quanta Workbench Community desktop preview by xiang chen](docs/workbench/welcome.png)](docs/workbench/README.md)

## About Quantatier

Quantatier develops tools for quantitative strategy research and workflows. **Workbench** combines local strategy editing, data checks and backtesting in one desktop workspace. **Darwin** provides desktop tools for historical backtesting and market-data management. **Cloud** provides strategy version management, backtest task coordination, and report analysis.

This community is a place to learn about the products, ask questions, share ideas, and follow updates.

## Products

[Workbench Community](docs/workbench/README.md) · [Historical Market Data](docs/workbench/data/README.md) · [Credits and terms](docs/workbench/README.md#design-and-credits)

### [Darwin](DOWNLOADS.md#darwin)

<a href="#start-with-darwin"><img src="./assets/quantadarwin-logo-white-plate.png" alt="Quantadarwin — Darwin product introduction" width="220"></a>

Darwin is the desktop application for quantitative strategy research.

#### Apps in Darwin

##### [Backtest](docs/darwin/local-backtesting.md)

Included with Darwin. Run historical strategy backtests and review statistics, charts, orders, and trades. Parameter optimization is available where supported.

##### [Backtest Pro](docs/darwin/cta-backtester-plus.md)

An optional app installed in Darwin. Run backtest tasks submitted by Cloud using local historical data and send the results back to Cloud.

[Getting started with Darwin →](#start-with-darwin) · [Ask the community](https://github.com/quantatier-apps/community/discussions)

### Cloud

<a href="#cloud"><img src="./assets/quantacloud-logo-white-plate.png" alt="Quantacloud — Cloud product introduction" width="220"></a>

Cloud supports preparing strategy versions, coordinating backtest tasks with Darwin, and reviewing returned results.

- [Strategy Workspace](docs/cloud/strategy-workspace.md)
- [Tasks & Results](docs/cloud/tasks-and-results.md)

Available features and workflows depend on the product version and configuration.

## Getting Started

### Start with Workbench

[Getting Started](GETTING_STARTED.md#start-with-quanta-workbench) · [Install the desktop preview](docs/workbench/user_guide/setup/install_community.md) · [Run one backtest](docs/workbench/user_guide/one_fill.md) · [Save your results](docs/workbench/user_guide/reports/save_report.md)

### Start with Darwin

Use [Getting Started](GETTING_STARTED.md) to choose an app guide. Follow the installation and setup instructions supplied with your distribution, then use the guide for that app's workflow and requirements.

## Updates and Releases

[Workbench availability](DOWNLOADS.md#workbench) · [Preview questions](SUPPORT.md#workbench-preview)

See [Darwin](DOWNLOADS.md#darwin) for the desktop installer and [Backtest Pro](DOWNLOADS.md#backtest-pro) for the optional app package. Browse version history in [GitHub Releases](https://github.com/quantatier-apps/community/releases).

Find product notes and updates in [Announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements).

## Community

### Help and Feedback

| What you need | Where to go |
| --- | --- |
| Help using or configuring an app | [Q&A](https://github.com/quantatier-apps/community/discussions/categories/q-a) |
| Report a reproducible defect or a specific improvement | [Issues](https://github.com/quantatier-apps/community/issues/new/choose) |
| Read official product changes and community notices | [Announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) |
| Discuss strategy design and backtest assumptions | [Engineering](https://github.com/quantatier-apps/community/discussions/categories/engineering) |

See the [Support guide](SUPPORT.md) for a question and issue checklist, or the [Contributing guide](CONTRIBUTING.md) for ways to participate.

When reporting a problem, describe what you were trying to do, what happened, and any steps that help explain it. **Do not share passwords, API keys, account information, private strategies, or other sensitive data in public.**

Corrections and improvements to the public documentation are welcome through pull requests or Issues. Product source code remains private; usage questions and suggestions can be discussed in the community.

## Business Inquiries

For custom development, integration, or other business inquiries, please contact [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com).

For product questions and feedback, visit [Discussions](https://github.com/quantatier-apps/community/discussions) or [Issues](https://github.com/quantatier-apps/community/issues).

Please do not post confidential business information in public discussions or issues.

## Third-Party Projects

Quantatier products may incorporate or integrate third-party projects. Those projects remain the property of their respective owners and are subject to their own licenses. Applicable notices and license information are provided with the relevant distribution.

### Libraries and Frameworks

Quantatier’s development uses libraries and frameworks including [PySide6](https://doc.qt.io/qtforpython/), [pyqtgraph](https://www.pyqtgraph.org/), [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/), [vn.py](https://github.com/vnpy/vnpy), [Vue](https://vuejs.org/), and [Element Plus](https://element-plus.org/). We thank their authors and contributors.

### References and Future Exploration

Quantatier also draws inspiration from the wider quantitative community, including [vectorbt](https://github.com/polakowo/vectorbt), [Zipline](https://github.com/quantopian/zipline), and Microsoft’s [Qlib](https://github.com/microsoft/qlib). These projects are not currently integrated. Their inclusion does not imply endorsement or partnership.

We thank the authors and contributors of these projects for their work.

---

<div align="center">

**Quantatier** · Built for practical quantitative workflows.

[Updates](https://github.com/quantatier-apps/community/discussions/categories/announcements) · [Discussions](https://github.com/quantatier-apps/community/discussions) · [Issues](https://github.com/quantatier-apps/community/issues) · [Business Inquiries](#business-inquiries)

</div>
