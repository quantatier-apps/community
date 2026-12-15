# <img src="../../assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="42"> Quanta Workbench Community

**Desktop research workspace** · Designed and developed by **xiang chen** · Quantatier

Edit a Python strategy, inspect historical prices and trace a backtest from the equity curve to individual trades in one local workspace.

> **[Request an invitation](#early-access)** to try the desktop app. There is no public installer yet. The first Community version focuses on offline research and includes no broker gateway. All prices and trades shown here are synthetic.

**[Download the RB sample CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb2505_synthetic_1m.csv)** · [Import and backtest guide](examples/README.md) · [Check results in a spreadsheet](check_a_backtest.md)

[Workspace](#start-with-a-question) · [Data](#check-the-inputs) · [Drawdown](#read-the-drawdown) · [Trades](#follow-a-position-reversal) · [Team review](#share-results-for-review) · [Feedback](#questions-and-feedback) · [Credits](#design-and-credits)

[![Quanta Workbench desktop with a strategy explorer, four research tasks and a terminal.](welcome.png)](welcome.png)

*The Welcome screen comes from a development build. The data, report and trade screenshots below come from earlier desktop tests. Controls may differ.*

## Start with a question

| Research question | In the desktop workspace |
| --- | --- |
| What triggers a trade? | Use **Explore Strategies** to open a strategy, or **Develop a Strategy** to write one. |
| Which prices will the strategy see? | Open **Import Market Data** to inspect a CSV before testing. |
| How much does slippage cost? | [Run the RB example twice](examples/README.md). Compare the same 45 simulated fills at two slippage settings. |
| How long did a loss last? | Open **Run a Backtest** and compare the equity curve with the drawdown. |

The RB tutorial uses one-minute bars. The screenshots below use two separate datasets. Start with the [hourly report](check_a_backtest.md#hourly-example) to check a drawdown or the [daily trade log](check_a_backtest.md#daily-example) to reconstruct a position.

## Check the inputs

**Hourly example · SYNTH.SHFE**

The file contains eight hourly observations per weekday. Across 522 sessions, the log flags 521 gaps between sessions. For this synthetic schedule those gaps are expected. With your own data, check the trading calendar before treating a gap as a missing observation.

[![Data Manager showing 4,176 synthetic hourly bars and the gap count.](import.png)](import.png)

In **Data Manager**, check the instrument, time zone and interval. **Backtest With These Bars** carries the selection into the backtest.

## Read the drawdown

**How long did it take to recover?** Equity peaked on 5 August 2025, reached its lowest point in that drawdown on 25 September and regained the previous peak on 4 November. That took **91 calendar days**.

*We selected this synthetic example for its rising curve to illustrate the report. It does not represent live returns or expected performance.*

[![Simulated hourly backtest with the largest drawdown marked on the equity curve, monthly returns and costs.](equity.png)](equity.png)

| Hourly bars | Sessions | Simulated fills | Maximum drawdown |
| ---: | ---: | ---: | ---: |
| 4,176 | 522 | 389 | −4.425% |

[Verify the three dates and balances](check_a_backtest.md#hourly-example) · [Open the hourly run’s daily ledger](samples/hourly/ledger.csv)

## Follow a position reversal

**Daily example · AUDIT.SHFE**

A separate test uses 265 daily bars and produces 19 simulated fills. On 2 July 2025 the strategy bought twice at 104.89. Why did it finish the day holding just one contract?

[![Trades showing two simulated buys at 104.89 with different offsets, CLOSE and OPEN.](trades.png)](trades.png)

Read the rows from the bottom up. Fill 2 closed the short. Fill 3 opened a long. The position moved from **one short → flat → one long**.

[Reconstruct the position](check_a_backtest.md#daily-example) · [Open the 19 simulated fills](samples/daily/fills.csv)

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

Could you explain the two buys using the CSV files alone? If a field or a step was unclear, tell us where you got stuck.

[Ask a question](https://github.com/quantatier-apps/community/discussions/categories/q-a) · [Report a documentation or sample issue](../../SUPPORT.md#workbench-preview) · [Follow announcements](https://github.com/quantatier-apps/community/discussions/categories/announcements)

Use the public samples only. Keep personal information, trading accounts, proprietary strategies and licensed data private.

## Design and credits

**Quanta Workbench · Quantatier**

xiang chen designed the application architecture, developed the desktop integration and created the research workflow, user interface and report layouts.

> Suggested credit
>
> xiang chen, *Quanta Workbench Community*, Quantatier, 2026.

© 2026 xiang chen. All rights reserved for original Quanta Workbench contributions. The application is closed source. Third-party components retain their own copyrights and licenses.

[Copyright and License Notice v1.0](COPYRIGHT.txt) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [File checksums](SHA256SUMS) · [Permission inquiries](../../README.md#business-inquiries)

[Quantatier products](../../README.md#products) · [Community guide](../../GETTING_STARTED.md)
