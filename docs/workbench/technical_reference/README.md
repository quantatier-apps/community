<sub>[Home](../../../README.md) / [Workbench](../README.md) / [Technical Articles](../engineering/README.md)</sub>

<a id="technical-reference"></a>

# T · Market Data Reference

[U · User Guides](../user_guide/README.md) · [Troubleshooting](../user_guide/README.md#workbench-answers)

Use these notes to check the numbers and timing behind a Community backtest. Each example identifies the input rows so you can reproduce the calculation independently.

<a id="bar-aggregation"></a>

## [T \[Market Data\] Bar Aggregation and Time Boundaries](bar_construction.md)

**How can a 15-minute bar and a 30-minute bar have identical prices but reach your strategy at different times?** Follow one morning of RB99 data through a trading break.

| What do you want to check? | Where to look |
| --- | --- |
| Which prices belong to a bar? | [Time boundaries](bar_construction.md#time-boundaries) |
| Can I reproduce all seven fields in a spreadsheet? | [The first 15 minutes](bar_construction.md#the-first-15-minutes) |
| What happens during a break or when a minute is missing? | [Trading breaks](bar_construction.md#trading-breaks) and [Missing minutes](bar_construction.md#missing-minutes) |
| When can my strategy use the close? | [Callback timing](bar_construction.md#callback-timing) |

<a id="trading-day-boundaries"></a>

## [T \[Market Data\] Time Zones and Trading Day Boundaries](time_zones_and_trading_days.md)

Community uses one time zone per database. Follow two New York sessions through a Shanghai database and check why the report includes Saturday.

| What do you want to check? | Where to look |
| --- | --- |
| Which time zone should I select when importing a CSV? | [Source time and database time](time_zones_and_trading_days.md#source-time-and-database-time) |
| Which dates include the entire session? | [A session across midnight](time_zones_and_trading_days.md#a-session-across-midnight) |
| Which close determines daily P&L? | [Daily results](time_zones_and_trading_days.md#daily-results) |

---

[Run your first backtest](../user_guide/one_fill.md) · [T · Technical Articles](../engineering/README.md) · [Historical Market Data](../data/README.md)
