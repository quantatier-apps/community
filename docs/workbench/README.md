# <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="42"> Quanta Workbench Community

**Desktop research workspace** · Designed and developed by **xiang chen** · Quantatier

Edit a Python strategy, inspect historical prices and run a backtest in one local workspace.

**[User Guide](user_guide/README.md)** · Follow the steps from installation and CSV import to your first backtest and parameter comparison.

[Download minute data](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb99_SHFE_import.csv) · [CSV format and source](examples/README.md)

> **[Request an invitation](#early-access)** to try the desktop app. There is no public installer yet. The first Community version focuses on offline research and includes no broker gateway.

[Workspace](#start-with-a-question) · [Team review](#share-results-for-review) · [Feedback](#questions-and-feedback) · [Credits](#design-and-credits)

[![Quanta Workbench desktop with a strategy explorer, four research tasks and a terminal.](welcome.png)](welcome.png)

*Welcome screen from the desktop development build.*

## Start with a question

| Research question | In the desktop workspace |
| --- | --- |
| What triggers a trade? | Open an existing strategy with **Explore Strategies** or write one with **Develop a Strategy**. |
| How should I prepare my prices? | Check the [CSV columns](examples/README.md#read-the-csv-format), then open **Import Market Data** and choose **View CSV**. |
| How do I run my first test? | [Import the one-minute history](user_guide/README.md#3-import-the-minute-bars) and choose **Backtest With These Bars**. |
| How sensitive is my strategy to the moving average window? | [Compare three settings](user_guide/README.md#6-compare-three-settings) and check the effect on trading costs and drawdown. |

The walkthrough uses **427,664 one-minute bars** from `rb99.SHFE`. The import file excludes one invalid row. The [guide](examples/README.md#download-the-data) explains the exclusion and links to the unchanged source file.

## Share results for review

A research team can import price files, test a strategy locally and share the exported fills and daily results as CSVs. A reviewer can then check a trade or request another run with different cost assumptions.

[![Illustrative workflow from an external price file to local research and review of exported results. The trading desk operates separately.](research_workflow.png)](research_workflow.png)

*Illustration by xiang chen. The trading desk shown here uses its own systems. This preview offers no broker connection or live trading.* [View full size](research_workflow.png)

## Early access

[![Request an invitation to try Quanta Workbench Community by email.](early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

**[Request an invitation by email](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)** · `qtstrategy_web@foxmail.com`

Tell me which operating system you use and one question you’d like to explore. For example, “I use Windows and want to see how much slippage changes my backtest results.”

Please keep your strategy code, market data and account details private.

## Questions and feedback

Did you get from the CSV header to your first report? If a step was unclear, tell us where you got stuck.

[Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) · [Report a documentation or sample issue](../../SUPPORT.md#workbench-preview) · [Follow announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements)

Please keep personal information, account details, private strategies and restricted data out of public discussions.

## Design and credits

**Quanta Workbench · Quantatier**

xiang chen designed the application architecture, developed the desktop integration and created the research workflow, user interface and report layouts.

> Suggested credit
>
> xiang chen, *Quanta Workbench Community*, Quantatier, 2026.

© 2026 xiang chen. All rights reserved for original Quanta Workbench contributions. The application is closed source. Third-party components retain their own copyrights and licenses.

[Copyright and License Notice v1.0](COPYRIGHT.txt) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [File checksums](SHA256SUMS) · [Permission inquiries](../../README.md#business-inquiries)

[Quantatier products](../../README.md#products) · [Community guide](../../GETTING_STARTED.md)
