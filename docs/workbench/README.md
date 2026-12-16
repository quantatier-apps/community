<p align="center">
  <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="Quantatier" width="58">
</p>

<h1 align="center">Quanta Workbench Community</h1>

<p align="center">Write a strategy, test it on historical prices and review the results on your desktop.</p>

<p align="center"><strong><a href="user_guide/README.md">Open the User Guide →</a></strong></p>

[![Workbench Welcome screen with strategy files, four research tasks and a terminal](welcome.png)](welcome.png)

<sub>Desktop preview by xiang chen for Quantatier. [Request an invitation](#early-access) to try it.</sub>

## Start with a question

How much does a change to one moving average affect trading costs and drawdown? Try the built-in strategy with three different settings. You can complete the exercise offline, without writing code or connecting a broker.

| Your task | Where to begin |
| --- | --- |
| Try the example | [Download the one-minute CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/data/rb99_SHFE_import.csv) for 427,664 bars of rb99.SHFE. |
| Bring your own prices | [Check the CSV format](data/README.md#read-the-csv-format) before you import. |
| Test a strategy | [Run a first backtest](user_guide/README.md#4-run-the-baseline) with the example settings. |
| Review the trade-offs | [Compare three settings](user_guide/README.md#6-compare-three-settings) on the same period. |

To inspect or change the trading rules, choose **Explore Strategies** on the Welcome screen. Choose **Develop a Strategy** to write your own in Python. Follow [Writing a Strategy in Quanta Workbench](https://github.com/quantatier-apps/community/discussions/24) to turn a moving average rule into a backtest and check its first fill.

## Share results for review

Export simulated trades and daily results as CSV files. A colleague can trace a change in equity to individual fills or ask you to repeat the test with different costs.

[![How market data moves through local research and team review, with a separate trading desk](research_workflow.png)](research_workflow.png)

<sub>Illustration by xiang chen. The trading desk uses separate systems. This preview has no broker gateway or live trading.</sub>

## Early access

The desktop preview is available by invitation. There is no public installer yet.

[![Quanta Workbench Community early access invitation](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

Email [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access) with your operating system and one question you would like to test.

> I use Windows and want to see how much slippage changes my backtest results.

Please keep your strategy code, market data and account details private.

## Questions and feedback

- [Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) about a step in the guide.
- [Report a problem](../../SUPPORT.md#workbench-preview) with the instructions or example data.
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
