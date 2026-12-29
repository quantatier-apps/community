<sub>[Home](../../README.md) / [Solution overview](../../README.md#solution-overview) / Quanta Workbench</sub>

<a id="quanta-workbench-community"></a>
<a id="how-workbench-works"></a>
<h1 align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="64"><br>
  How Workbench Works
</h1>

<p align="center">
  <a href="#team-review">Team&nbsp;review</a> &nbsp;·&nbsp;
  <a href="#integration">Integration</a> &nbsp;·&nbsp;
  <a href="#research-workflow">Worked&nbsp;example</a> &nbsp;·&nbsp;
  <a href="#get-started">Get&nbsp;started</a> &nbsp;·&nbsp;
  <a href="#early-access">Request&nbsp;access</a>
</p>

Two backtests buy two contracts at 107. The second run loses 20 more. [Compare the trades and the cost assumptions](#same-fill-different-costs) to see why.

**Quanta Workbench Community** is Quantatier’s free desktop edition. It replays historical prices, simulates trades and calculates daily results. A colleague can repeat the test using the same files and settings.

![The data team supplies prices. Workbench Community simulates trades and exports results. A reviewer repeats the test. The firm manages approvals and live trading in its own systems.](research_responsibilities.png)

<p align="center">
  <a href="research_responsibilities.png">View full size</a> &nbsp;·&nbsp;
  <a href="../../README.md#solution-overview">See Community in a research team's workflow</a>
</p>

**Trading stays with the firm.** Your investment and risk teams decide whether to request another test or approve a strategy. Your trading desk handles live orders and broker reconciliation. Community 0.1.12 has no live trading connection.

<details>
<summary>View the workflow from market data vendors to the trading desk</summary>

[![The green area shows the local Workbench workflow, with the data source, reviewers and trading desk outside it.](research_workflow.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png)

[View full diagram](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png) · Illustration by xiang chen

</details>

## Team review

Start with one strategy and one date range. Give the reviewer the inputs first. Compare results after the reviewer has recorded their own run.

| What to share | How to prepare it |
| --- | --- |
| Historical prices | Prepare a [price CSV](user_guide/data_to_bars.md) from your data source. Check the symbol, time zone, interval and date range in Data Manager. |
| Strategy and assumptions | Keep the exact Python file you ran. Record its parameters, the Workbench version, contract settings, commission and slippage in a [run record](user_guide/research/run_record.md). |
| Simulated trades | [Export the trades](user_guide/reports/save_report.md) when there are fills. Compare time, direction, quantity and price before looking at profit and loss. |
| Daily results | Save the daily CSV separately. [Reconcile the closing position](user_guide/reports/reconcile_fill.md), costs and net P&L. Keep a separate folder for each run. |

The two CSV exports contain results. You keep the source data, strategy and settings alongside them. [Try an independent review](user_guide/research/research_review.md) with the five-day sample.

### Integration

If your data team already produces a price CSV and your reviewers use a spreadsheet, start with the [import format](data/README.md#read-the-csv-format) and [export columns](user_guide/reports/save_report.md#save-each-table-separately).

For a different workflow, [contact Quantatier about integration](mailto:qtstrategy_web@foxmail.com?subject=Workbench%20integration). Describe the current input, the tool that needs the results and one step you want to automate. We can assess custom development separately. Leave out private files, code and credentials.

## Research workflow

**What happens if slippage doubles?** Keep the data and trading rule fixed. Change only the slippage setting. The example uses 75 synthetic one-minute bars for `demo01.LOCAL`. You can [check the arithmetic without installing](user_guide/one_fill.md#explain-the-fill) or [run the example on Ubuntu](#get-started).

| Step | What to check in Workbench |
| --- | --- |
| [Check the prices](user_guide/one_fill.md#check-the-data-before-running) | In Data Manager, verify the symbol, time zone and 75 rows for 9 January 2026. |
| [Define the rule](user_guide/one_fill.md#load-the-strategy) | Buy two contracts when the completed 15-minute close is at least three points above the average of the last two completed 30-minute closes. |
| [Run the baseline](user_guide/one_fill.md#run-the-baseline) | In Backtest Manager, set the multiplier to 10, commission to 0.0001 and slippage to 1. Record the settings. |
| [Trace the fill](user_guide/one_fill.md#explain-the-fill) | The 09:59 close of 108 is four points above the average of 104. The buy limit is 108. The next minute opens at 107 and the simulated order fills there. |
| [Check the report](user_guide/reports/reconcile_fill.md) | Match the fill to the closing position of two. [Save the trades and daily results](user_guide/reports/save_report.md) before the next run. |
| [Change one setting](user_guide/one_fill.md#keep-the-evidence-and-change-one-number) | Increase slippage to 2. Compare the two trade rows before comparing net profit and loss. |

#### Same fill, different costs

| From the exports | Baseline | Second run |
| --- | ---: | ---: |
| Buy at 10:00 | 2 at 107 | 2 at 107 |
| Gross P&L at the last close of 105 | −40.000 | −40.000 |
| Commission | 0.214 | 0.214 |
| Slippage cost | 20.000 | 40.000 |
| **Net P&L** | **−60.214** | **−80.214** |

One extra point costs **1 × 2 contracts × 10 = 20**. In this example Workbench accounts for slippage separately, so the fill stays at 107. If your trade changes, [compare the inputs](user_guide/answers/compare_runs.md) before attributing the difference to slippage.

Restore slippage to 1 and check that the original trade and net P&L return. Then [try the same method with commission](user_guide/research/repeat_run.md).

## Get started

Community 0.1.12 is an invitation-only preview for Ubuntu 22.04 LTS on amd64. [Request free access](#early-access) or [install Community](user_guide/setup/install_community.md) if you have the package.

**[Run your first backtest with 75 one-minute bars](user_guide/one_fill.md)**. The guide includes a Python strategy and fictional prices. Once you have both files, you can complete the exercise offline.

<details>
<summary>Compare the example with the Trades tab</summary>

[![The completed backtest shows a buy of two contracts at 107 in Trades.](user_guide/screens/practice_trade.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png)

[View full size](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png) · [Explain the fill](user_guide/one_fill.md#explain-the-fill)

</details>

## Early access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Ubuntu 22.04 on amd64 and want to see how slippage changes my results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

<details>
<summary>View the Community invitation</summary>

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

</details>

## Reading series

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

## Community and feedback

- [Troubleshoot a problem](user_guide/README.md#workbench-answers) with strategies, data or results.
- [Ask a question or report a problem](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml). [See what to include](../../SUPPORT.md#workbench-preview) if an import or backtest fails.
- [Request a feature or suggest a correction](https://github.com/quantatier-apps/community/issues/new/choose) through Issues.
- [Follow Workbench updates](https://github.com/quantatier-apps/community/discussions/31).

Keep personal information, account details, private strategies and restricted data out of public posts.

## Design and credits

**xiang chen** designed the Workbench application architecture and research workflow, developed the desktop integration and created the interface and report layouts.

© 2026 xiang chen. All rights reserved for original Quanta Workbench contributions. The application is closed source. Third-party components retain their own copyrights and licenses.

[Copyright and License Notice v1.0](COPYRIGHT.txt) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [File checksums](SHA256SUMS)

<details>
<summary>How to credit Workbench and request permission</summary>

xiang chen, *Quanta Workbench Community*, Quantatier, 2026.

[Contact Quantatier about reuse](../../README.md#business-inquiries)

</details>

---

[Home](../../README.md) · [Get started](../../GETTING_STARTED.md) · [Documentation](../README.md) · [Back to the diagram](#how-workbench-works)
