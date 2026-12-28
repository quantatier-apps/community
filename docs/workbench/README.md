<p align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

<h1 align="center">Quanta Workbench Community</h1>

<p align="center">Backtest a Python strategy on your desktop. Follow a signal from the price chart to the daily result.</p>

## Get started

**[Workbench Documentation →](user_guide/README.md)** · [Install Community](user_guide/setup/install_community.md) · [Request an invitation](#early-access)

[Run your first backtest with 75 one-minute bars](user_guide/one_fill.md). The guide includes a Python strategy and fictional prices. Import the CSV, run one day and find a single simulated buy of two contracts at 107. You can complete the exercise offline once you have the files.

Community 0.1.12 is an invitation-only preview for Ubuntu 22.04 LTS on amd64. You can [work through the numbers](user_guide/one_fill.md#explain-the-fill) while you wait.

[![The completed backtest shows a buy of two contracts at 107 in Trades.](user_guide/screens/practice_trade.png)](user_guide/one_fill.md#explain-the-fill)

## Research workflow

**Why does the same trade cost 20 more on the second run?** With two contracts and a multiplier of ten, one extra point of slippage costs 2 × 10 × 1. The fill stays at 107. Daily net P&L moves from −60.214 to −80.214.

[Save the first report](user_guide/reports/save_report.md) before you [change slippage](user_guide/one_fill.md#keep-the-evidence-and-change-one-number). If the trade itself changes, [compare the inputs](user_guide/answers/compare_runs.md).

## Reading series

Pick a task in the **[U · User Guides](user_guide/README.md)**. Each guide tells you what to check on screen.

| Your next question | Where to start |
| --- | --- |
| Can I use my own prices? | [U01B · Check a CSV](user_guide/data_to_bars.md) or [U03 · Choose a free data source](user_guide/provider_setup.md) |
| Where do I enter my Alpaca or Massive keys? | [U03C · Use your keys outside Workbench](user_guide/datafeed_settings.md) |
| Can I reuse the bars I imported? | [U04B · Find your data after reopening](user_guide/setup/workspace_files.md) |
| Why is my strategy list empty? | [U02A · Find and load a strategy](user_guide/answers/empty_strategy_list.md) |
| What happens if I change the entry rule? | [U05A · Make a copy](user_guide/strategy/strategy_copy.md) and [U05B · Test the threshold](user_guide/strategy/entry_check.md) |
| How do I measure a drawdown? | [U06A · Run five days](user_guide/backtests/run_range.md#five-days), [U07B · Check the figures](user_guide/reports/read_metrics.md) and [U08B · Find the recovery](user_guide/charts/drawdown_path.md) |
| Could someone repeat my result? | [U09A · Record the inputs](user_guide/research/run_record.md) and [U09C · Ask another reader to check](user_guide/research/research_review.md) |

[Open the full U series](user_guide/README.md) · [See what changed in the guides](guide_changes.md)

[![Historical prices enter the local research workflow. Researchers share results for review with a separate trading desk.](research_workflow.png)](research_workflow.png)

<sub>Illustration by xiang chen. The trading desk uses separate systems. This preview has no broker gateway or live trading.</sub>

<a id="strategy-essentials"></a>
<a id="technical-reference"></a>
<a id="t04--technical-reference"></a>

## Further reading

[T · Published technical articles](engineering/README.md) explore trade costs, strategy code and timing. For a specific calculation, [look up bar boundaries or trading days](technical_reference/README.md).

## Early access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Ubuntu 22.04 on amd64 and want to see how slippage changes my results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

## Community and feedback

- [U02 · Workbench Answers](user_guide/README.md#workbench-answers) for problems with strategies, data or results.
- [Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) about the guide or a strategy example.
- [Report a problem](../../SUPPORT.md#workbench-preview) with the instructions or sample data.
- [Follow announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) for product updates.

Keep personal information, account details, private strategies and restricted data out of public discussions.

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

[← All Quantatier products](../../README.md#products)
