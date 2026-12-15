<div align="center">

<h1><img src="./assets/quantatier-header-q-corner-v1.1r2.png" width="42" alt="">Quantatier</h1>

Tools for quantitative research and strategy workflows

<a href="docs/workbench/README.md"><img src="./assets/quantatier_badge_workbench.png" width="94" height="26" alt="Workbench"></a>&#8201;&#8201;<a href="#darwin"><img src="./assets/quantatier-badge-darwin-compact.png" width="66" height="26" alt="Darwin"></a>&#8201;&#8201;<a href="#cloud"><img src="./assets/quantatier-badge-cloud-compact.png" width="62" height="26" alt="Cloud"></a>&#8201;&#8201;<a href="https://github.com/quantatier-apps/community/discussions"><img src="./assets/quantatier-badge-community-compact.png" width="96" height="26" alt="Community"></a>

<sub><a href="GETTING_STARTED.md">Getting Started</a>&#8201;·&#8201;<a href="DOWNLOADS.md">Downloads</a>&#8201;·&#8201;<a href="https://github.com/quantatier-apps/community/discussions/categories/announcements">Updates</a>&#8201;·&#8201;<a href="https://github.com/quantatier-apps/community/issues/new/choose">Report&#160;an&#160;Issue</a></sub>

</div>

---

## About Quantatier

Quantatier develops tools for quantitative strategy research and workflows. **Workbench** combines local strategy editing, data checks and backtesting in one desktop workspace. **Darwin** provides desktop tools for historical backtesting and market-data management. **Cloud** provides strategy version management, backtest task coordination, and report analysis.

This community is a place to learn about the products, ask questions, share ideas, and follow updates.

## Community Guides

| Guide | What you will find |
| --- | --- |
| [Getting Started](GETTING_STARTED.md) | Product guides and where to begin with Workbench, Darwin or Cloud. |
| [Support](SUPPORT.md) | Where to ask a question, report a problem, and include useful details. |
| [Contributing](CONTRIBUTING.md) | How to participate in discussions and improve the public documentation. |

## Products

### [Quanta Workbench Community](docs/workbench/README.md)

**[Request an invitation](docs/workbench/README.md#early-access)** to try the desktop app. There is no public Workbench installer yet.

**[Download the RB sample CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb2505_synthetic_1m.csv)** · [Follow the import and backtest guide](docs/workbench/examples/README.md)

Explore 1,920 synthetic one-minute bars in a spreadsheet, or use the desktop preview to see how a change in slippage affects the same 45 simulated fills. The first Community version focuses on offline research and includes no broker gateway.

Why did two buys leave the strategy just one contract long? [Follow the trades](docs/workbench/check_a_backtest.md#daily-example) or [trace a 91-day drawdown](docs/workbench/check_a_backtest.md#hourly-example) in a browser or spreadsheet. Both examples use synthetic data.

[![Quanta Workbench Community desktop preview by xiang chen](docs/workbench/welcome.png)](docs/workbench/README.md)

[Explore the desktop](docs/workbench/README.md) · [Check a backtest](docs/workbench/check_a_backtest.md) · [Give feedback](SUPPORT.md#workbench-preview) · [Credits and terms](docs/workbench/README.md#design-and-credits)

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

[Follow two buys in the daily example](docs/workbench/check_a_backtest.md#daily-example) and explain why the strategy finished the day with just one long contract.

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
| Read the maintainers' series on quantitative systems design | [Engineering](https://github.com/quantatier-apps/community/discussions/categories/engineering) |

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
