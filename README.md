<p align="center">
  <img src="assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

# Quanta Workbench Community

Backtest a Python strategy on your desktop. Trace each simulated trade and see how costs affect your results.

**[Get Started](#start-here)** · [Announcements](https://github.com/quantatier-apps/community/discussions/31) · [User Guides](https://github.com/quantatier-apps/community/discussions/1) · [Technical Articles](https://github.com/quantatier-apps/community/discussions/11) · [Discussions](https://github.com/quantatier-apps/community/discussions) · [Releases](https://github.com/quantatier-apps/community/releases)

**Ubuntu 22.04 LTS** · amd64 · [Request a preview invitation](docs/workbench/README.md#early-access)

<a id="getting-started"></a>
<a id="start-with-workbench"></a>

## Start here

| [Install Workbench](docs/workbench/user_guide/setup/install_community.md) | [Run your first backtest](docs/workbench/user_guide/one_fill.md) | [Save your results](docs/workbench/user_guide/reports/save_report.md) |
| --- | --- | --- |
| Have the `.deb`? [Install in Terminal](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal). | Trace one simulated trade. | Export trades and daily results. |

The first exercise includes a strategy and 75 synthetic one-minute bars. You can run it without writing code or signing up for market data.

For a longer test, try [five days of prices](docs/workbench/user_guide/backtests/run_range.md#five-days) or [400,000 one-minute bars](docs/workbench/user_guide/backtests/run_range.md#long-run). All three practice files use **LOCAL** and simulated prices.

<p align="center">
  <a href="docs/workbench/user_guide/backtests/run_range.md#five-days"><img src="docs/workbench/user_guide/screens/five_day_report.png" width="640" alt="Workbench report showing the equity curve, drawdown and recovery over five simulated trading days"></a><br>
  <em>Sample report from the <a href="docs/workbench/user_guide/backtests/run_range.md#five-days">five-day exercise</a>.</em>
</p>

<a id="community-guides"></a>
<a id="workbench-documentation"></a>

## Documentation & Articles

| [U · User Guides](https://github.com/quantatier-apps/community/discussions/1) | [T · Technical Articles](https://github.com/quantatier-apps/community/discussions/11) |
| --- | --- |
| Import prices, run a strategy and check your report against a worked example. | See how bar timing, pending orders and trading costs affect a backtest. |
| [Browse guides by task](https://github.com/quantatier-apps/community/discussions/1) | [Browse articles by topic](https://github.com/quantatier-apps/community/discussions/11) |

### Quick reference

[Guide index](docs/workbench/user_guide/README.md) · [Technical article index](docs/workbench/engineering/README.md) · [Get help](SUPPORT.md#workbench-preview)

<details open>
<summary><strong>Installation &amp; Setup</strong></summary>

- [U \[Installation & Setup\] Install Quanta Workbench Community on Ubuntu](docs/workbench/user_guide/setup/install_community.md)
- [U \[Installation & Setup\] Locate Strategies, Market Data and Exported Results](docs/workbench/user_guide/setup/workspace_files.md)
- [U \[Installation & Setup\] Back Up Your Workspace and Verify an Upgrade](docs/workbench/user_guide/setup/upgrade_check.md)

<sub>[Browse Installation & Setup](docs/workbench/user_guide/README.md#installation-and-setup)</sub>

</details>

<details>
<summary><strong>Getting Started</strong></summary>

- [U \[Getting Started\] Run Your First Backtest with Sample Data](docs/workbench/user_guide/one_fill.md)
- [U \[Getting Started\] Import and Verify Historical Market Data](docs/workbench/user_guide/data_to_bars.md)
- [U \[Getting Started\] Trace a Simulated Trade Across a Trading Break](docs/workbench/user_guide/first_backtest.md)

<sub>[Browse Getting Started](docs/workbench/user_guide/README.md#getting-started)</sub>

</details>

<details>
<summary><strong>Market Data</strong></summary>

[Use your own CSV](docs/workbench/user_guide/data_to_bars.md) · [Choose a data source](docs/workbench/user_guide/provider_setup.md) · [Find imported bars](docs/workbench/user_guide/data_to_bars.md#3-check-the-stored-rows)

- [U \[Market Data\] Download Daily Stock Data from Massive](docs/workbench/user_guide/massive.md)
- [U \[Market Data\] Download One-Minute Stock Data from Alpaca](docs/workbench/user_guide/alpaca.md)
- [U \[Market Data\] Import CSV Files Without Configuring Datafeed](docs/workbench/user_guide/datafeed_settings.md)

<sub>[Browse Market Data](docs/workbench/user_guide/README.md#market-data)</sub>

</details>

<details>
<summary><strong>Strategy Development</strong></summary>

- [U \[Strategy Development\] Create a Working Copy of a Python Strategy](docs/workbench/user_guide/strategy/strategy_copy.md)
- [U \[Strategy Development\] Test Entry Conditions at the Threshold](docs/workbench/user_guide/strategy/entry_check.md)
- [U \[Strategy Development\] Troubleshoot a Strategy with No Fills](docs/workbench/user_guide/strategy/debug_strategy.md)

<sub>[Browse Strategy Development](docs/workbench/user_guide/README.md#strategy-development)</sub>

</details>

<details>
<summary><strong>Backtesting</strong></summary>

- [U \[Backtesting\] Set the Contract, Bar Interval and Date Range](docs/workbench/user_guide/backtests/run_range.md)
- [U \[Backtesting\] Configure Commission, Slippage and Contract Settings](docs/workbench/user_guide/backtests/cost_inputs.md)
- [U \[Backtesting\] Verify the Settings Used in a Completed Backtest](docs/workbench/user_guide/backtests/run_checks.md)

<sub>[Browse Backtesting](docs/workbench/user_guide/README.md#running-backtests)</sub>

</details>

<details>
<summary><strong>Reports</strong></summary>

- [U \[Reports\] Reconcile Simulated Fills and Closing Positions](docs/workbench/user_guide/reports/reconcile_fill.md)
- [U \[Reports\] Verify Net Return and Maximum Drawdown](docs/workbench/user_guide/reports/read_metrics.md)
- [U \[Reports\] Export Trades and Daily Results and Record Backtest Settings](docs/workbench/user_guide/reports/save_report.md)

<sub>[Browse Reports](docs/workbench/user_guide/README.md#reading-reports)</sub>

</details>

<details>
<summary><strong>Charts &amp; Visualization</strong></summary>

- [U \[Charts\] Trace Equity Changes on Days Without Trades](docs/workbench/user_guide/charts/equity_curve.md)
- [U \[Charts\] Identify Drawdown and Recovery Periods](docs/workbench/user_guide/charts/drawdown_path.md)
- [U \[Charts\] Plot Simulated Trades Against Minute Prices in a Spreadsheet](docs/workbench/user_guide/charts/price_context.md)

<sub>[Browse Charts](docs/workbench/user_guide/README.md#charts-and-visualization)</sub>

</details>

<details>
<summary><strong>Research Workflow</strong></summary>

- [U \[Research Workflow\] Record Backtest Inputs and Results](docs/workbench/user_guide/research/run_record.md)
- [U \[Research Workflow\] Repeat a Baseline Backtest After Changing Commission](docs/workbench/user_guide/research/repeat_run.md)
- [U \[Research Workflow\] Prepare a Backtest for Independent Reproduction](docs/workbench/user_guide/research/research_review.md)

<sub>[Browse Research Workflow](docs/workbench/user_guide/README.md#research-workflow)</sub>

</details>

<details>
<summary><strong>Troubleshooting</strong></summary>

- [U \[Troubleshooting\] Resolve an Empty Strategy List](docs/workbench/user_guide/answers/empty_strategy_list.md)
- [U \[Troubleshooting\] Locate Missing Historical Bars After CSV Import](docs/workbench/user_guide/answers/find_my_bars.md)
- [U \[Troubleshooting\] Identify Differences Between Backtest Results](docs/workbench/user_guide/answers/compare_runs.md)

<sub>[Browse Troubleshooting](docs/workbench/user_guide/README.md#workbench-answers)</sub>

</details>

[First backtest walkthrough](docs/workbench/user_guide/README.md#start-here) · [Historical market data](docs/workbench/data/README.md) · [Back to the guide index](#workbench-documentation)

<a id="updates-and-releases"></a>
<a id="help-and-feedback"></a>

## Community

[Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) · [Report an issue](https://github.com/quantatier-apps/community/issues/new/choose) · [All announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) · [Engineering discussions](https://github.com/quantatier-apps/community/discussions/categories/engineering)

Use the [support guide](SUPPORT.md) to describe a problem or the [contributing guide](CONTRIBUTING.md) to suggest a change to the documentation. **Keep passwords, API keys, account details and private strategies out of public posts.**

<a id="products"></a>
<a id="darwin"></a>
<a id="apps-in-darwin"></a>
<a id="backtest"></a>
<a id="backtest-pro"></a>
<a id="start-with-darwin"></a>
<a id="cloud"></a>

[Workbench overview](docs/workbench/README.md) · [Desktop screenshot](docs/workbench/welcome.png) · [Preview availability](DOWNLOADS.md#workbench) · [Product guides](GETTING_STARTED.md) · [Release history](https://github.com/quantatier-apps/community/releases)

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

<a id="about-quantatier"></a>
<a id="quantatier"></a>

---

Quanta Workbench Community by **Quantatier** · [Credits and terms](docs/workbench/README.md#design-and-credits) · [Business inquiries](#business-inquiries)
