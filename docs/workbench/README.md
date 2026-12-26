<p align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

<h1 align="center">Quanta Workbench Community</h1>

<p align="center">Test a trading idea on your desktop. Compare the costs, drawdown and simulated trades behind each result.</p>

## Get started

| [Request early access](#early-access) | [Run a backtest](user_guide/README.md) | [Write a strategy](https://github.com/quantatier-apps/community/discussions/24) |
| --- | --- | --- |
| Tell us what you’d like to test and which OS you use. | Compare three settings of a built-in strategy without writing code. | Write a Python rule and trace its first simulated fill. |

The guides explain how to [import one-minute bars from your provider](data/README.md). The desktop app is available by invitation only.

[![Quanta Workbench Welcome screen with strategy files, research tasks and a terminal](welcome.png)](welcome.png)

## Research workflow

**Does a faster moving average increase trading costs?** Set the fast average to 8, 10 and 12 bars in three separate runs. Keep the slow average at 20 bars and use the same price history for each run. Compare costs and drawdown, then export the trades and daily results as CSV files for review.

[![Historical prices enter the local research workflow. Researchers share results for review with a separate trading desk.](research_workflow.png)](research_workflow.png)

<sub>Illustration by xiang chen. The trading desk uses separate systems. This preview has no broker gateway or live trading.</sub>

## Strategy essentials

Write one Python strategy, backtest it on one day of RB99 minute data and verify the simulated trade in the report.

| Tutorial | What you’ll do |
| --- | --- |
| [01 · Start Here](https://github.com/quantatier-apps/community/discussions/24) | Save the Python strategy and load it in Workbench. |
| [02 · Calculate a Moving Average from 30-Minute Bars](https://github.com/quantatier-apps/community/discussions/25) | Check the first moving average against two closing prices in the one-minute CSV. |
| [03 · Backtest a 15-Minute Entry Rule](https://github.com/quantatier-apps/community/discussions/26) | Trace the six price comparisons across 23 completed bars and identify the 11:30 entry signal. |
| [04 · Verify Simulated Fills and Net P&L](https://github.com/quantatier-apps/community/discussions/27) | Verify the 13:30 fill, deduct trading costs and compare two entry thresholds. |

## Technical Reference

[**01 · Bar Construction**](technical_reference/bar_construction.md) · Why does an hourly RB99 bar contain only 45 one-minute bars? Reproduce the calculation in a spreadsheet and see when your strategy receives the close.

[**02 · Time Zones and Trading Days**](technical_reference/time_zones_and_trading_days.md) · Choose backtest dates when a session crosses midnight and check how Workbench groups daily P&L.

[Browse the Technical Reference →](technical_reference/README.md)

## Early access

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you’d like to test.

> I use Windows and want to see how much slippage changes my backtest results.

Keep your strategy code, market data and account details private.

**Verify your invitation.** This page is the official access point for Quanta Workbench Community. There is no public installer. If you receive an unexpected download or find a copy on another site, [check with Quantatier](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation) before opening it. The [file checksums](SHA256SUMS) cover the public materials on this page only.

**Sharing the preview.** You can share a link to the [public guide](user_guide/README.md). Invitations and private download links are personal. Please don’t redistribute preview builds or private materials. Third-party licenses still apply.

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

## Community and feedback

- [Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) about the guide or a strategy example.
- [Report a problem](../../SUPPORT.md#workbench-preview) with the instructions or CSV import.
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
