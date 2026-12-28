<p align="center">
  <img src="assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

# Quanta Workbench Community

Backtest a Python strategy on your desktop. Trace each simulated trade and see how costs affect your results.

**Ubuntu 22.04 LTS** · amd64 · [Request a preview invitation](docs/workbench/README.md#early-access)

<a id="getting-started"></a>
<a id="start-with-workbench"></a>

## Start here

| 01 · [Install Workbench](docs/workbench/user_guide/setup/install_community.md) | 02 · [Run your first backtest](docs/workbench/user_guide/one_fill.md) | 03 · [Save your results](docs/workbench/user_guide/reports/save_report.md) |
| --- | --- | --- |
| Have the `.deb`? [Install in Terminal](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal). | Trace one simulated trade. | Export trades and daily results. |

The first exercise includes a strategy and 75 synthetic one-minute bars. You can run it without writing code or signing up for market data.

For a longer test, try [five days of prices](docs/workbench/user_guide/backtests/run_range.md#five-days) or [400,000 one-minute bars](docs/workbench/user_guide/backtests/run_range.md#long-run). All three practice files use **LOCAL** and simulated prices.

<p align="center">
  <a href="docs/workbench/user_guide/backtests/run_range.md#five-days"><img src="docs/workbench/user_guide/screens/five_day_report.png" width="640" alt="Workbench report showing the equity curve, drawdown and recovery over five simulated trading days"></a><br>
  <em>Sample report from the <a href="docs/workbench/user_guide/backtests/run_range.md#five-days">five-day exercise</a>.</em>
</p>

<a id="community-guides"></a>

## Workbench Documentation

[All 27 guides](docs/workbench/user_guide/README.md) · [Technical articles](docs/workbench/engineering/README.md) · [Get help](SUPPORT.md#workbench-preview)

<details open>
<summary><strong>Installation &amp; Setup</strong></summary>

- [U04A · Install Community and open your first workspace](docs/workbench/user_guide/setup/install_community.md)
- [U04B · Find your strategy, market data and results after reopening](docs/workbench/user_guide/setup/workspace_files.md)
- [U04C · Check your work before and after an upgrade](docs/workbench/user_guide/setup/upgrade_check.md)

<sub>[Open chapter U04](docs/workbench/user_guide/README.md#installation-and-setup)</sub>

</details>

<details>
<summary><strong>Getting Started</strong></summary>

- [U01A · Your first backtest with 75 one-minute bars](docs/workbench/user_guide/one_fill.md)
- [U01B · Check your data before the first backtest](docs/workbench/user_guide/data_to_bars.md)
- [U01C · Trace a simulated fill across a trading break](docs/workbench/user_guide/first_backtest.md)

<sub>[Open chapter U01](docs/workbench/user_guide/README.md#getting-started)</sub>

</details>

<details>
<summary><strong>Market Data</strong></summary>

[Use your own CSV](docs/workbench/user_guide/data_to_bars.md) · [Choose a data source](docs/workbench/user_guide/provider_setup.md) · [Find imported bars](docs/workbench/user_guide/data_to_bars.md#3-check-the-stored-rows)

- [U03A · Download daily stock bars from Massive](docs/workbench/user_guide/massive.md)
- [U03B · Download one-minute stock bars from Alpaca](docs/workbench/user_guide/alpaca.md)
- [U03C · Do I need to set up Datafeed or enter API keys?](docs/workbench/user_guide/datafeed_settings.md)

<sub>[Open chapter U03](docs/workbench/user_guide/README.md#market-data)</sub>

</details>

<details>
<summary><strong>Strategy Development</strong></summary>

- [U05A · Make a working copy of a strategy](docs/workbench/user_guide/strategy/strategy_copy.md)
- [U05B · Test an entry rule at the exact threshold](docs/workbench/user_guide/strategy/entry_check.md)
- [U05C · Find out why a strategy produced no fills](docs/workbench/user_guide/strategy/debug_strategy.md)

<sub>[Open chapter U05](docs/workbench/user_guide/README.md#strategy-development)</sub>

</details>

<details>
<summary><strong>Running Backtests</strong></summary>

- [U06A · Set the contract, bar interval and test dates](docs/workbench/user_guide/backtests/run_range.md)
- [U06B · Enter trading costs in the right units](docs/workbench/user_guide/backtests/cost_inputs.md)
- [U06C · Verify the settings that actually ran](docs/workbench/user_guide/backtests/run_checks.md)

<sub>[Open chapter U06](docs/workbench/user_guide/README.md#running-backtests)</sub>

</details>

<details>
<summary><strong>Reading Reports</strong></summary>

- [U07A · Match a simulated fill to the closing position](docs/workbench/user_guide/reports/reconcile_fill.md)
- [U07B · Check net return and maximum drawdown](docs/workbench/user_guide/reports/read_metrics.md)
- [U07C · Save trades, daily results and run assumptions](docs/workbench/user_guide/reports/save_report.md)

<sub>[Open chapter U07](docs/workbench/user_guide/README.md#reading-reports)</sub>

</details>

<details>
<summary><strong>Charts &amp; Visualization</strong></summary>

- [U08A · Trace a drop in equity to a day with no fills](docs/workbench/user_guide/charts/equity_curve.md)
- [U08B · Check whether a drawdown has recovered](docs/workbench/user_guide/charts/drawdown_path.md)
- [U08C · Plot a simulated fill against minute prices](docs/workbench/user_guide/charts/price_context.md)

<sub>[Open chapter U08](docs/workbench/user_guide/README.md#charts-and-visualization)</sub>

</details>

<details>
<summary><strong>Research Workflow</strong></summary>

- [U09A · Keep a research record you can use again](docs/workbench/user_guide/research/run_record.md)
- [U09B · Run a control before and after a change](docs/workbench/user_guide/research/repeat_run.md)
- [U09C · Ask someone else to reproduce one result](docs/workbench/user_guide/research/research_review.md)

<sub>[Open chapter U09](docs/workbench/user_guide/README.md#research-workflow)</sub>

</details>

<details>
<summary><strong>Troubleshooting</strong></summary>

- [U02A · Why is my strategy list empty?](docs/workbench/user_guide/answers/empty_strategy_list.md)
- [U02B · I opened my CSV. Where are the rest of my bars?](docs/workbench/user_guide/answers/find_my_bars.md)
- [U02C · Why did my backtest change?](docs/workbench/user_guide/answers/compare_runs.md)

<sub>[Open chapter U02](docs/workbench/user_guide/README.md#workbench-answers)</sub>

</details>

[First backtest walkthrough](docs/workbench/user_guide/README.md#start-here) · [Historical market data](docs/workbench/data/README.md) · [Back to the guide index](#workbench-documentation)

<a id="updates-and-releases"></a>
<a id="help-and-feedback"></a>

## Community

[Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) · [Report an issue](https://github.com/quantatier-apps/community/issues/new/choose) · [Announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) · [Engineering discussions](https://github.com/quantatier-apps/community/discussions/categories/engineering)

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
