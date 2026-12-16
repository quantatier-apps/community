<p align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

<h1 align="center">Quanta Workbench Community</h1>

<p align="center"><strong>From a trading idea to a tested strategy.</strong><br>
Test a trading rule on historical prices and review the trades, costs and drawdown on your desktop.</p>

<p align="center"><strong><a href="#early-access">Request early access →</a></strong><br>
<sub>The desktop preview is by invitation. The guides and sample data are public.</sub></p>

[![Quanta Workbench Welcome screen with strategy files, research tasks and a terminal](welcome.png)](welcome.png)

## Get started

| [01 · Explore market data](data/README.md) | [02 · Run a backtest](user_guide/README.md) | [03 · Write a strategy](https://github.com/quantatier-apps/community/discussions/24) |
| --- | --- | --- |
| Download one-minute bars or check the CSV format for your own prices. | Compare three settings of a built-in strategy without writing code. | Write a moving average rule in Python and check its first simulated fill. |

## Research workflow

**Does a faster moving average increase trading costs?** Keep the same price history and change only the length of the fast average. Compare drawdown and costs across the three runs, then export the trades and daily results as CSV files so a colleague can review them.

[![Historical prices enter the local research workflow. Researchers share results for review with a separate trading desk.](research_workflow.png)](research_workflow.png)

<sub>Illustration by xiang chen. The trading desk uses separate systems. This preview has no broker gateway or live trading.</sub>

## Strategy essentials

**Why did a signal at 11:30 lead to a simulated fill at 13:30?** Follow one Python strategy from the first price it reads to the trade in the report.

| Part | What you’ll investigate |
| --- | --- |
| [01 · Overview](https://github.com/quantatier-apps/community/discussions/24) | Turn a trading idea into a rule you can test. |
| [02 · Data access](https://github.com/quantatier-apps/community/discussions/25) | Calculate a moving average from two 30-minute closes using one-minute data. |
| [03 · Events and timeframes](https://github.com/quantatier-apps/community/discussions/26) | Check the rule every 15 minutes while the backtest advances minute by minute. |
| [04 · Trade execution](https://github.com/quantatier-apps/community/discussions/27) | Match the order to the next available bar and verify the fill time and price. |

## Early access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Windows and want to see how much slippage changes my backtest results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

## Community and feedback

- [Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) about the guide or a strategy example.
- [Report a problem](../../SUPPORT.md#workbench-preview) with the instructions or sample data.
- [Follow announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements) for product updates.

Keep personal information, account details, private strategies and restricted data out of public discussions.

## Design and credits

xiang chen designed the application architecture, developed the desktop integration and created the research workflow, user interface and report layouts.

© 2026 xiang chen. All rights reserved for original Quanta Workbench contributions. The application is closed source. Third-party components retain their own copyrights and licenses.

<details>
<summary>Suggested credit and permissions</summary>

xiang chen, *Quanta Workbench Community*, Quantatier, 2026.

[Permission inquiries](../../README.md#business-inquiries)

</details>

- [Copyright and License Notice v1.0](COPYRIGHT.txt)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [File checksums](SHA256SUMS)

---

[← All Quantatier products](../../README.md#products)
