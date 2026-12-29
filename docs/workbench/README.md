<a id="quanta-workbench-community"></a>
<h1 align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="80"><br>
  Quanta Workbench Community
</h1>

<p align="center">
  <a href="../../README.md">Home</a> &nbsp;·&nbsp;
  <strong><a href="#get-started">Get Started</a></strong> &nbsp;·&nbsp;
  <a href="user_guide/README.md">User Guides</a> &nbsp;·&nbsp;
  <a href="engineering/README.md">Technical Articles</a> &nbsp;·&nbsp;
  <a href="https://github.com/quantatier-apps/community/issues/new/choose">Issues</a>
</p>

## How Workbench Works

Follow a trading idea from historical prices to simulated fills, daily results and an independent review.

[![The green area shows the local Workbench workflow, with the data source, reviewers and trading desk outside it.](research_workflow.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png)

<p align="center">
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow.png">View full diagram</a> &nbsp;·&nbsp;
  <a href="#research-workflow">Worked example</a><br>
  <sub>Illustration by xiang chen</sub>
</p>

In the green area, you import a price CSV, run a backtest and export trades and daily results for review. The trading desk and broker use separate systems. Community 0.1.12 has no live trading connection.

### Research workflow

Start with a question you can test. Fix the data and the rule, record a baseline, then change one assumption. Compare individual trades before you compare total profit and loss.

**What happens if slippage doubles?** Write down your prediction and follow one trade through both runs. The example uses 75 synthetic one-minute bars for `demo01.LOCAL`.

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

Restore slippage to 1 and check that the original trade and net P&L return. Keep the [run record](user_guide/research/run_record.md) so another reader can [check the results independently](user_guide/research/research_review.md). Then [try the same method with commission](user_guide/research/repeat_run.md).

## Get started

Community 0.1.12 is an invitation-only preview for Ubuntu 22.04 LTS on amd64. [Request an invitation](#early-access) or [install Community](user_guide/setup/install_community.md) if you have the package.

**[Run your first backtest with 75 one-minute bars](user_guide/one_fill.md)**. The guide includes a Python strategy and fictional prices. Once you have both files, you can complete the exercise offline.

<details>
<summary>Compare the example with the Trades tab</summary>

[![The completed backtest shows a buy of two contracts at 107 in Trades.](user_guide/screens/practice_trade.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png)

[View full size](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png) · [Explain the fill](user_guide/one_fill.md#explain-the-fill)

</details>

## Reading series

[U · User Guides](user_guide/README.md) · [Guide changes](guide_changes.md)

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

## Early access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Ubuntu 22.04 on amd64 and want to see how slippage changes my results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

## Community and feedback

- [Troubleshooting](user_guide/README.md#workbench-answers) for problems with strategies, data or results.
- [Ask a question or report a problem](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml) about Workbench, a strategy example or sample data.
- [See what to include](../../SUPPORT.md#workbench-preview) if an import or backtest fails.
- [Follow announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) for product updates.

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

[Home](../../README.md) · [Products](../../README.md#products) · [Back to the diagram](#how-workbench-works)
