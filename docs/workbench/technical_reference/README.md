<sub>[Quanta Workbench Community](../README.md) / [T · Technical Articles](../engineering/README.md)</sub>

<a id="technical-reference"></a>

# T04 · Technical Reference

[U · User Guides](../user_guide/README.md) · [U02 · Workbench Answers](../user_guide/README.md#workbench-answers)

Use these notes to check the numbers and timing behind a Community backtest. Each example identifies the input rows so you can reproduce the calculation independently.

<a id="01--bar-construction"></a>

## [T04A · Bar Construction](bar_construction.md)

**How can a 15-minute bar and a 30-minute bar have identical prices but reach your strategy at different times?** Follow one morning of RB99 data through a trading break.

| What do you want to check? | Where to look |
| --- | --- |
| Which prices belong to a bar? | [T04A · Time boundaries](bar_construction.md#time-boundaries) |
| Can I reproduce all seven fields in a spreadsheet? | [T04A · The first 15 minutes](bar_construction.md#the-first-15-minutes) |
| What happens during a break or when a minute is missing? | [T04A · Trading breaks](bar_construction.md#trading-breaks) and [T04A · Missing minutes](bar_construction.md#missing-minutes) |
| When can my strategy use the close? | [T04A · Callback timing](bar_construction.md#callback-timing) |

<a id="02--time-zones-and-trading-days"></a>

## [T04B · Time Zones and Trading Days](time_zones_and_trading_days.md)

Community uses one time zone per database. Follow two New York sessions through a Shanghai database and check why the report includes Saturday.

| What do you want to check? | Where to look |
| --- | --- |
| Which time zone should I select when importing a CSV? | [T04B · Source time and database time](time_zones_and_trading_days.md#source-time-and-database-time) |
| Which dates include the entire session? | [T04B · A session across midnight](time_zones_and_trading_days.md#a-session-across-midnight) |
| Which close determines daily P&L? | [T04B · Daily results](time_zones_and_trading_days.md#daily-results) |

---

[U01A · Run your first backtest](../user_guide/one_fill.md) · [T · Published technical articles](../engineering/README.md) · [Historical Market Data](../data/README.md)
