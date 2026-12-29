<sub>[Home](../../../README.md) / [Workbench](../README.md) / [Technical Articles](../engineering/README.md) / [Market Data](README.md)</sub>

# T [Market Data] Time Zones and Trading Day Boundaries

**Choose backtest dates in the time zone shown in Data Manager.** Community uses one time zone per database. The same clock determines which intraday bars enter a backtest, when [bar windows](bar_construction.md#time-boundaries) start and which date receives each fill.

## Source time and database time

1. In **Data Manager**, check **Data time zone**. Workbench defaults to the computer’s time zone on first setup and keeps the saved setting. Selecting an exchange does not change it.
2. In **Import CSV**, set **Source time zone** to the clock used in the file. For example, choose `America/New_York` if the file records a New York open as `09:30`. If an intraday timestamp includes `Z` or a numeric UTC offset, that offset identifies the instant.
3. Check the first and last imported timestamps. In **Backtest Manager**, set **From** and **To** to cover those dates. Both dates are included.

Daily and weekly CSV rows carry date labels. Workbench preserves the source date even when converting a minute from the same session would move it to another day.

## A session across midnight

Consider a Friday session on **9 January 2026**. The example uses synthetic data with one bar for every minute of the [regular US equity session](https://www.nyse.com/trade/hours-calendars). Each label marks the start of a minute.

| New York time | Shanghai database time | Bars |
| --- | --- | ---: |
| Fri 9 Jan, 09:30–10:59 | Fri 9 Jan, 22:30–23:59 | 90 |
| Fri 9 Jan, 11:00–15:59 | Sat 10 Jan, 00:00–04:59 | 300 |

In Shanghai, **To = 9 January** ends the replay after the first 90 minutes of Friday’s session. **To = 10 January** includes the other 300 minutes. The Saturday timestamps still represent Friday trading in New York.

The offset changes with daylight saving time. On 9 March 2026 the same New York session runs from 21:30 to 04:00 the next day in Shanghai. Check the timestamps for the dates you are testing.

## Daily results

Community groups intraday bars and fills by **calendar day in the database time zone**. A day covers `[00:00, next 00:00)`, so a bar labelled 00:00 belongs to the new day. The last replayed bar on that date supplies the closing price for daily P&L. A date with no bars adds no daily row.

We replayed two complete synthetic sessions, 8 and 9 January 2026, in separate databases using the Community 0.1.12 desktop preview. Each session contained 390 one-minute bars.

| Data time zone | From through To | Bars replayed | Dates in Daily results |
| --- | --- | ---: | --- |
| New York | 8–9 Jan | 780 | 8, 9 Jan |
| Shanghai | 8–9 Jan | 480 | 8, 9 Jan |
| Shanghai | 8–10 Jan | 780 | 8, 9, 10 Jan |

In the last run, **9 January** combines the final 300 minutes of Thursday’s session with the first 90 minutes of Friday’s session. Extending the range restores the missing minutes. It leaves the daily boundaries in place.

Before comparing daily returns or drawdowns with an exchange report, check **Daily results** and **Trades** against the same time zone and closing times. Changing a saved time zone does not convert previously stored timestamps.

---

[Bar Aggregation and Time Boundaries](bar_construction.md) · [User Guide](../user_guide/README.md)

Related reading · [Import and Verify Historical Market Data](../user_guide/data_to_bars.md) · [Set the Contract, Bar Interval and Date Range](../user_guide/backtests/run_range.md)
