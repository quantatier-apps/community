<a id="quanta-workbench-community"></a>
<h1 align="center">
  <img src="assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="64"><br>
  Quanta Workbench
</h1>

<p align="center">
  Quantatier’s desktop workspace for testing Python strategies and reviewing simulated trades.
</p>

<p align="center">
  <strong>Community</strong> · Free preview by invitation · Ubuntu 22.04 LTS (amd64)
</p>

| [For individuals](#your-first-backtest) | [For research teams ↗](https://quantatier-apps.github.io/qtstrategy-showcase/#custom) |
| :--- | :--- |
| Run your first backtest with sample data, or [check a trade by hand](docs/workbench/user_guide/one_fill.md#explain-the-fill) before installing. | See how Workbench fits into your team's research process, from market data to performance review. |
| **[Get started](GETTING_STARTED.md)** · [Request access](docs/workbench/README.md#early-access) · [User guides](https://github.com/quantatier-apps/community/discussions/1) | **[Explore solutions ↗](https://quantatier-apps.github.io/qtstrategy-showcase/#custom)** · [Deployment and integration ↗](https://quantatier-apps.github.io/qtstrategy-showcase/#integration) |

[![Quanta Workbench on Ubuntu showing the strategy settings, equity and drawdown curves, monthly returns and trading costs for 1,000 simulated sessions.](docs/workbench/user_guide/screens/long_report.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/long_report.png)

<p align="center">
  <strong>Community backtest</strong> · 1,000 sessions · 400,000 synthetic bars<br>
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/long_report.png">View full size</a> &nbsp;·&nbsp;
  <a href="docs/workbench/user_guide/backtests/run_range.md#long-run">Reproduce this report</a> &nbsp;·&nbsp;
  <a href="#solution-overview">Community workflow</a>
</p>

<a id="solution-overview"></a>

## Community Research Workflow

The green area shows what you can do on your desktop with **Quanta Workbench Community**. Import historical prices, backtest a Python strategy and trace each simulated trade to the costs and P&L in the daily report.

You can export trades and daily results for review. Risk approval, live trading and broker reconciliation stay with your firm's systems.

[![Research workflow showing how Workbench connects historical prices, strategy testing and performance review, with the trading desk and broker outside the desktop application.](docs/workbench/research_workflow.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png)

<p align="center">
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png">View full diagram</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README.md#how-workbench-works">How Workbench Works</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README.md#data-import-export">Data import &amp; export</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README.md#reproducing-a-backtest">Reproduce a backtest</a><br>
  <sub>Illustration by xiang chen</sub>
</p>

### Business Inquiries

For custom projects, see [deployment and integration options](https://quantatier-apps.github.io/qtstrategy-showcase/#integration) or email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com). Leave out private data, strategy code and credentials.

<a id="getting-started"></a>
<a id="start-with-workbench"></a>
<a id="start-here"></a>

## Your first backtest

**New to Community?** [Request an invitation](docs/workbench/README.md#early-access) for Ubuntu 22.04 LTS (amd64). There is no public Workbench installer.

**Want to see the result first?** [Check one simulated trade by hand](docs/workbench/user_guide/one_fill.md#explain-the-fill). Two contracts fill at 107. Why does doubling slippage increase the loss by 20 while the fill stays the same?

**Already have the package?** [Get started](GETTING_STARTED.md) with a Python strategy and 75 synthetic one-minute bars. You can run the exercise offline without writing code or signing up for market data.

| [Install](docs/workbench/user_guide/setup/install_community.md) | [Backtest](docs/workbench/user_guide/one_fill.md) | [Export](docs/workbench/user_guide/reports/save_report.md) |
| --- | --- | --- |
| Install the `.deb` with the [Terminal commands](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal). | Check that two contracts fill at 107. | Save trades and daily results as CSV files. |

[Compare the two runs](docs/workbench/README.md#same-fill-different-costs). Then try the [five-day exercise](docs/workbench/user_guide/backtests/run_range.md#five-days) and compare your drawdown with the [five-day report](docs/workbench/user_guide/screens/five_day_report.png). All three exercises use synthetic prices on the **LOCAL** exchange.

<a id="community-guides"></a>
<a id="workbench-documentation"></a>
<a id="documentation--articles"></a>

## Documentation

| [U · User Guides](https://github.com/quantatier-apps/community/discussions/1) | [T · Technical Articles](https://github.com/quantatier-apps/community/discussions/11) |
| --- | --- |
| Import prices, test a rule, read the report and repeat a study with the same inputs. | Investigate bar timing, order execution and how a backtest accounts for costs. |
| [Browse by task →](docs/workbench/user_guide/README.md) | [Browse by topic →](docs/workbench/engineering/README.md) |

<a id="quick-reference"></a>

<details>
<summary>Browse all nine guide topics on this page</summary>

[First backtest walkthrough](#start-here) · [Historical market data](docs/workbench/data/README.md)

**[Installation &amp; Setup](docs/workbench/user_guide/README.md#installation-and-setup)**

- [U \[Installation & Setup\] Install Quanta Workbench Community on Ubuntu](docs/workbench/user_guide/setup/install_community.md)
- [U \[Installation & Setup\] Locate Strategies, Market Data and Exported Results](docs/workbench/user_guide/setup/workspace_files.md)
- [U \[Installation & Setup\] Back Up Your Workspace and Verify an Upgrade](docs/workbench/user_guide/setup/upgrade_check.md)

**[Getting Started](docs/workbench/user_guide/README.md#getting-started)**

- [U \[Getting Started\] Run Your First Backtest with Sample Data](docs/workbench/user_guide/one_fill.md)
- [U \[Getting Started\] Import and Verify Historical Market Data](docs/workbench/user_guide/data_to_bars.md)
- [U \[Getting Started\] Trace a Simulated Trade Across a Trading Break](docs/workbench/user_guide/first_backtest.md)

**[Market Data](docs/workbench/user_guide/README.md#market-data)**

- [Choose a data source](docs/workbench/user_guide/provider_setup.md) · [Check stored rows](docs/workbench/user_guide/data_to_bars.md#3-check-the-stored-rows)
- [U \[Market Data\] Download Daily Stock Data from Massive](docs/workbench/user_guide/massive.md)
- [U \[Market Data\] Download One-Minute Stock Data from Alpaca](docs/workbench/user_guide/alpaca.md)
- [U \[Market Data\] Import CSV Files Without Configuring Datafeed](docs/workbench/user_guide/datafeed_settings.md)

**[Strategy Development](docs/workbench/user_guide/README.md#strategy-development)**

- [U \[Strategy Development\] Create a Working Copy of a Python Strategy](docs/workbench/user_guide/strategy/strategy_copy.md)
- [U \[Strategy Development\] Test Entry Conditions at the Threshold](docs/workbench/user_guide/strategy/entry_check.md)
- [U \[Strategy Development\] Troubleshoot a Strategy with No Fills](docs/workbench/user_guide/strategy/debug_strategy.md)

**[Backtesting](docs/workbench/user_guide/README.md#running-backtests)**

- [U \[Backtesting\] Set the Contract, Bar Interval and Date Range](docs/workbench/user_guide/backtests/run_range.md)
- [U \[Backtesting\] Configure Commission, Slippage and Contract Settings](docs/workbench/user_guide/backtests/cost_inputs.md)
- [U \[Backtesting\] Verify the Settings Used in a Completed Backtest](docs/workbench/user_guide/backtests/run_checks.md)

**[Reports](docs/workbench/user_guide/README.md#reading-reports)**

- [U \[Reports\] Reconcile Simulated Fills and Closing Positions](docs/workbench/user_guide/reports/reconcile_fill.md)
- [U \[Reports\] Verify Net Return and Maximum Drawdown](docs/workbench/user_guide/reports/read_metrics.md)
- [U \[Reports\] Export Trades and Daily Results and Record Backtest Settings](docs/workbench/user_guide/reports/save_report.md)

**[Charts &amp; Visualization](docs/workbench/user_guide/README.md#charts-and-visualization)**

- [U \[Charts\] Trace Equity Changes on Days Without Trades](docs/workbench/user_guide/charts/equity_curve.md)
- [U \[Charts\] Identify Drawdown and Recovery Periods](docs/workbench/user_guide/charts/drawdown_path.md)
- [U \[Charts\] Plot Simulated Trades Against Minute Prices in a Spreadsheet](docs/workbench/user_guide/charts/price_context.md)

**[Research Workflow](docs/workbench/user_guide/README.md#research-workflow)**

- [U \[Research Workflow\] Record Backtest Inputs and Results](docs/workbench/user_guide/research/run_record.md)
- [U \[Research Workflow\] Repeat a Baseline Backtest After Changing Commission](docs/workbench/user_guide/research/repeat_run.md)
- [U \[Research Workflow\] Prepare a Backtest for Independent Reproduction](docs/workbench/user_guide/research/research_review.md)

**[Troubleshooting](docs/workbench/user_guide/README.md#workbench-answers)**

- [U \[Troubleshooting\] Resolve an Empty Strategy List](docs/workbench/user_guide/answers/empty_strategy_list.md)
- [U \[Troubleshooting\] Locate Missing Historical Bars After CSV Import](docs/workbench/user_guide/answers/find_my_bars.md)
- [U \[Troubleshooting\] Identify Differences Between Backtest Results](docs/workbench/user_guide/answers/compare_runs.md)

[Back to the guide index](#workbench-documentation)

</details>

<a id="updates-and-releases"></a>
<a id="help-and-feedback"></a>
<a id="community"></a>

## Updates and support

[Product News & Updates](https://github.com/quantatier-apps/community/discussions/31) · [Practice files](DOWNLOADS.md#workbench) · [Get help](SUPPORT.md#workbench-preview)

[Search existing issues](https://github.com/quantatier-apps/community/issues) or [open a new issue](https://github.com/quantatier-apps/community/issues/new/choose). Keep passwords, API keys, account details and private strategies out of public posts.

<a id="products"></a>

<details>
<summary>More Workbench resources</summary>

- [Documentation](docs/README.md) · [Desktop screenshot](docs/workbench/welcome.png) · [Guide changes](docs/workbench/guide_changes.md)
- [Discussions](https://github.com/quantatier-apps/community/discussions) · [Support](SUPPORT.md) · [Contributing](CONTRIBUTING.md)

</details>

<details>
<summary>Third-party projects and acknowledgements</summary>

## Third-Party Projects

Quantatier products may incorporate or integrate third-party projects. Those projects remain the property of their respective owners and are subject to their own licenses. Applicable notices and license information are provided with the relevant distribution.

### Libraries and Frameworks

Quantatier’s development uses libraries and frameworks including [PySide6](https://doc.qt.io/qtforpython/), [pyqtgraph](https://www.pyqtgraph.org/), [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/), [vn.py](https://github.com/vnpy/vnpy), [Vue](https://vuejs.org/), and [Element Plus](https://element-plus.org/). We thank their authors and contributors.

### References and Future Exploration

Quantatier also draws inspiration from the wider quantitative community, including [vectorbt](https://github.com/polakowo/vectorbt), [Zipline](https://github.com/quantopian/zipline), and Microsoft’s [Qlib](https://github.com/microsoft/qlib). These projects are not currently integrated. Their inclusion does not imply endorsement or partnership.

We thank the authors and contributors of these projects for their work.

</details>

<a id="about-quantatier"></a>
<a id="quantatier"></a>

---

Quanta Workbench Community by **Quantatier** · [Credits and terms](docs/workbench/README.md#design-and-credits) · [Business inquiries](#business-inquiries)
