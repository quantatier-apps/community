<sub>[← Quanta Workbench Community](../README.md)</sub>

# Technical Reference

Use these notes to check the numbers and timing behind a Community backtest. Each example identifies the input rows so you can reproduce the calculation independently.

## [01 · Bar Construction](bar_construction.md)

**How can a 15-minute bar and a 30-minute bar have identical prices but reach your strategy at different times?** Follow one morning of RB99 data through a trading break.

| What do you want to check? | Where to look |
| --- | --- |
| Which prices belong to a bar? | [Time boundaries](bar_construction.md#time-boundaries) |
| Can I reproduce all seven fields in a spreadsheet? | [The first 15 minutes](bar_construction.md#the-first-15-minutes) |
| What happens during a break or when a minute is missing? | [Trading breaks](bar_construction.md#trading-breaks) and [Missing minutes](bar_construction.md#missing-minutes) |
| When can my strategy use the close? | [Callback timing](bar_construction.md#callback-timing) |

---

[Run your first backtest](../user_guide/README.md) · [Write a strategy](https://github.com/quantatier-apps/community/discussions/24) · [Historical Market Data](../data/README.md)
