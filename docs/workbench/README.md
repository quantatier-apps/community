<sub>[Home](../../README.md) / [Community workflow](../../README.md#solution-overview) / How Workbench Works</sub>

<a id="quanta-workbench-community"></a>
<a id="how-workbench-works"></a>
<h1 align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="64"><br>
  How Workbench Works
</h1>

<p align="center">
  <a href="#research-workflow">Research workflow</a> &nbsp;·&nbsp;
  <a href="#data-import-export">Data import &amp; export</a> &nbsp;·&nbsp;
  <a href="#reproducing-a-backtest">Reproducing a backtest</a> &nbsp;·&nbsp;
  <a href="#get-started">Get started</a> &nbsp;·&nbsp;
  <a href="#early-access">Request access</a>
</p>

## Community Overview

**Quanta Workbench Community** is a free desktop workspace for testing Python strategies on historical prices. You can inspect the bars behind a signal, trace a simulated order to its fill and check how the report calculates profit and loss (P&L). Community 0.1.12 runs these tests locally and has no live trading connection.

[![A research example in Community. Import 75 one-minute bars, check the strategy's signal, trace a simulated buy at 107, calculate the day's loss and repeat the run with a higher cost.](community_research.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/community_research.png)

<p align="center">
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/community_research.png">View full diagram</a> &nbsp;·&nbsp;
  <a href="user_guide/one_fill.md">Run this example</a><br>
  <sub>Illustration by xiang chen</sub>
</p>

<details>
<summary>How Community fits into a research team · roles and responsibilities</summary>

The data team supplies historical prices. A researcher runs the simulation in Community and exports the results. A reviewer can repeat the run with the same inputs. The firm handles risk approval, live orders and broker reconciliation in its own systems.

[![Responsibilities of the data team, researcher, reviewer and trading desk.](research_responsibilities.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_responsibilities.png)

[View the responsibilities diagram](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_responsibilities.png) · Illustration by xiang chen

[![The green area shows the local Workbench workflow, with the data source, reviewers and trading desk outside it.](research_workflow.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png)

[View the workflow diagram](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png) · [Community workflow on the homepage](../../README.md#solution-overview)

</details>

## Research Workflow

**Why does a buy at 107 show a loss when the strategy never sells?** Follow one order through 75 synthetic one-minute bars for `demo01.LOCAL`. You can [check the calculation by hand](user_guide/one_fill.md#explain-the-fill) or [run the backtest on Ubuntu](#get-started).

| Step | What to check in Community |
| --- | --- |
| [Inspect the prices](user_guide/one_fill.md#check-the-data-before-running) | In Data Manager, check the symbol, time zone and 75 rows from 09:00 to 10:14 on 9 January 2026. |
| [Read the Python strategy](user_guide/one_fill.md#load-the-strategy) | It buys two contracts once a completed 15-minute close is at least three points above the average of the last two completed 30-minute closes. |
| [Run the baseline](user_guide/one_fill.md#run-the-baseline) | In Backtest Manager, set the multiplier to 10, the commission rate to 0.0001 and slippage to 1. |
| [Trace the order](user_guide/one_fill.md#explain-the-fill) | The 09:59 close of 108 clears the threshold. The two 30-minute closes average 104. The strategy submits a buy limit at 108. The next minute opens at 107, where the simulator fills both contracts. |
| [Reconcile the report](user_guide/reports/reconcile_fill.md) | In **Trades**, find the 10:00 buy. In **Daily results**, check that the closing position is still two contracts. The final close of 105 values that open position. |

The price fell two points after the buy. With two contracts and a multiplier of 10, the open position contributes **(105 − 107) × 2 × 10 = −40** to the day's P&L. Commission and slippage bring the net result to **−60.214**.

### Same fill, different costs

[Save the baseline](#data-import-export), then [increase slippage from 1 to 2](user_guide/one_fill.md#keep-the-evidence-and-change-one-number). Leave the data, strategy and all other settings unchanged.

| From the exports | Baseline | Second run |
| --- | ---: | ---: |
| Buy at 10:00 | 2 at 107 | 2 at 107 |
| Gross P&L at the last close of 105 | −40.000 | −40.000 |
| Commission | 0.214 | 0.214 |
| Slippage cost | 20.000 | 40.000 |
| **Net P&L** | **−60.214** | **−80.214** |

In this example Workbench records slippage as a separate cost. The fill stays at 107. The extra point costs **1 × 2 contracts × 10 = 20**, which explains the entire difference.

<a id="integration"></a>
<a id="data-import-export"></a>

## Data Import & Export

**Bring in historical prices.** Prepare a UTF-8 CSV with one instrument, exchange and interval per file. Include `datetime`, `open`, `high`, `low`, `close` and `volume`. Sort the rows from earliest to latest and remove duplicate timestamps. [Check the CSV format](data/README.md#read-the-csv-format) for optional columns.

In [Data Manager](user_guide/data_to_bars.md), check **Source time zone** and **Data time zone**, then verify the row count and first and last bars. [Load the Python strategy](user_guide/one_fill.md#load-the-strategy) separately from the **strategies** folder.

**Save the results before the next completed run replaces the report.** [Export each table separately](user_guide/reports/save_report.md#save-each-table-separately).

| In the report | Suggested filename | What you can check |
| --- | --- | --- |
| **Download trades ↓** | `quanta_backtest_trades.csv` | Time, direction, quantity and price of each simulated fill |
| **Daily results → Save CSV ↓** | `quanta_daily_results.csv` | Closing price, position, costs, P&L and equity for each day |

If there are no fills, the trade download is hidden. Save the daily results and record zero fills. The exports contain table rows. They cannot reopen the interactive report or restore the original strategy and settings.

<a id="team-review"></a>

## Reproducing a Backtest

Keep a separate folder for each run. Use the [blank run record](user_guide/research/run_record.txt) or [see a completed example](user_guide/research/run_record.md).

| Keep | Record |
| --- | --- |
| Original price CSV | Symbol, exchange, interval, date range, row count and both time zones |
| Exact Python file | Strategy class, parameter values and Community version |
| Backtest settings | Initial capital, multiplier, tick size, commission rate and slippage |
| Report exports | Trade rows when available, daily results and the one setting you changed |

**Repeat the baseline.** Restore slippage to 1 and run the same test again. Check the 10:00 buy of two at 107 first. Then check the closing position and the daily net P&L of **−60.214** in the CSV.

If the trade differs, [compare the prices, strategy and settings](user_guide/answers/compare_runs.md). If the trade matches, [check the closing price and costs](user_guide/reports/reconcile_fill.md). You can then [vary commission](user_guide/research/repeat_run.md) or [repeat a five-day study with another reader](user_guide/research/research_review.md).

## Get Started

Community 0.1.12 is an invitation-only preview for Ubuntu 22.04 LTS on amd64. [Request free access](#early-access) or [install Community](user_guide/setup/install_community.md) if you have the package.

**[Run your first backtest with 75 one-minute bars](user_guide/one_fill.md)**. The guide includes a Python strategy and fictional prices. Once you have both files, you can complete the exercise offline.

<details>
<summary>Compare the example with the Trades tab</summary>

[![The completed backtest shows a buy of two contracts at 107 in Trades.](user_guide/screens/practice_trade.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png)

[View full size](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png) · [Explain the fill](user_guide/one_fill.md#explain-the-fill)

</details>

## Early Access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Ubuntu 22.04 on amd64 and want to see how slippage changes my results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

<details>
<summary>View the Community invitation</summary>

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

</details>

<a id="reading-series"></a>
<a id="documentation-resources"></a>

## Documentation & Resources

[U · User Guides](https://github.com/quantatier-apps/community/discussions/1) · [T · Technical Articles](https://github.com/quantatier-apps/community/discussions/11) · [Browse all guides](user_guide/README.md) · [Guide changes](guide_changes.md)

<details>
<summary>Find a guide by question</summary>

| Your next question | Where to start |
| --- | --- |
| Can I use my own prices? | [Check a CSV](user_guide/data_to_bars.md) or [Choose a free data source](user_guide/provider_setup.md) |
| Where do I enter my Alpaca or Massive keys? | [Use your keys outside Workbench](user_guide/datafeed_settings.md) |
| Can I reuse the bars I imported? | [Find your data after reopening](user_guide/setup/workspace_files.md) |
| Why is my strategy list empty? | [Find and load a strategy](user_guide/answers/empty_strategy_list.md) |
| What happens if I change the entry rule? | [Make a copy](user_guide/strategy/strategy_copy.md) and [Test the threshold](user_guide/strategy/entry_check.md) |
| How do I measure a drawdown? | [Run five days](user_guide/backtests/run_range.md#five-days), [Check the figures](user_guide/reports/read_metrics.md) and [Find the recovery](user_guide/charts/drawdown_path.md) |
| Could someone repeat my result? | [Record the inputs](user_guide/research/run_record.md) and [Ask another reader to check](user_guide/research/research_review.md) |

</details>

<a id="strategy-essentials"></a>
<a id="technical-reference"></a>

### Further reading

[T · Technical Articles](engineering/README.md) explore trade costs, strategy code and timing. For a specific calculation, [look up bar boundaries or trading days](technical_reference/README.md).

## Community and Feedback

- [Troubleshoot a problem](user_guide/README.md#workbench-answers) with strategies, data or results.
- [Ask a question or report a problem](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml). [See what to include](../../SUPPORT.md#workbench-preview) if an import or backtest fails.
- [Request a feature or suggest a correction](https://github.com/quantatier-apps/community/issues/new/choose) through Issues.
- [Follow Workbench updates](https://github.com/quantatier-apps/community/discussions/31).

Keep personal information, account details, private strategies and restricted data out of public posts.

## Design and Credits

**xiang chen** designed the Workbench application architecture and research workflow, developed the desktop integration and created the interface and report layouts.

© 2026 xiang chen. All rights reserved for original Quanta Workbench contributions. The application is closed source. Third-party components retain their own copyrights and licenses.

[Copyright and License Notice v1.0](COPYRIGHT.txt) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [File checksums](SHA256SUMS)

<details>
<summary>How to credit Workbench and request permission</summary>

xiang chen, *Quanta Workbench Community*, Quantatier, 2026.

[Contact Quantatier about reuse](../../README.md#business-inquiries)

</details>

---

[Home](../../README.md) · [Get started](../../GETTING_STARTED.md) · [Documentation](../README.md) · [Back to top](#how-workbench-works)
