<sub>[Home](../../../README.md) / [Workbench](../README.md) / [Technical Articles](../engineering/README.md) / [Market Data](README.md)</sub>

# T [Market Data] Bar Aggregation and Time Boundaries

**Why does the 10:00 hourly bar contain only 45 one-minute bars?** On 2 January 2018, RB99 trading paused from 10:15 to 10:30. The hour still ended at 11:00. Workbench used the 45 minutes available within that hour.

These rules apply to standard strategy callbacks when you backtest with completed one-minute bars in the Community 0.1.11 desktop preview. You can check the prices below in a spreadsheet.

[CSV format](../data/README.md#read-the-csv-format) · [Import instructions](../user_guide/README.md#3-import-the-minute-bars)

The example uses `rb99.SHFE` and the `Asia/Shanghai` source time zone. Your provider’s prices and row numbers may differ. All times below are Shanghai time. Row numbers count the header as row 1 in the unfiltered file.

## Time boundaries

A bar carries its **start time**. Its window includes the start and excludes the end, written as `[start, end)`. The minute labelled `09:14` covers `[09:14, 09:15)`. The minute labelled `09:15` starts the next quarter hour.

| Bar label | Window | One-minute labels inside the window |
| --- | --- | --- |
| 09:00 · 15 min | `[09:00, 09:15)` | 09:00 through 09:14 |
| 09:15 · 15 min | `[09:15, 09:30)` | 09:15 through 09:29 |
| 09:00 · 30 min | `[09:00, 09:30)` | 09:00 through 09:29 |
| 09:00 · 1 hour | `[09:00, 10:00)` | 09:00 through 09:59 |

Intraday windows start at fixed intervals from midnight in the replay time zone. An hourly window always starts on the hour, even if trading opens at 09:30. A break or a late first observation leaves the boundaries in place. If the first available minute is 09:05, the first 15-minute bar still carries the label 09:00 and opens at the 09:05 open.

When built from one-minute data, daily bars start at midnight, weekly bars on Monday and monthly bars on the first day of the month. An overnight session can therefore cross a daily boundary. See [Time Zones and Trading Day Boundaries](time_zones_and_trading_days.md) to check which minutes fall on each date in your database.

## The first 15 minutes

Open the CSV and select **rows 2–16** on 2 January 2018. Row 16 is the 09:14 minute. Row 17 belongs to the next window.

| Field | Calculation | Spreadsheet | Result |
| --- | --- | --- | ---: |
| Open | First open | `=D2` | 3789.7143 |
| High | Highest high | `=MAX(E2:E16)` | 3797.8226 |
| Low | Lowest low | `=MIN(F2:F16)` | 3783.0430 |
| Close | Last close | `=G16` | 3786.4973 |
| Volume | Sum of volume | `=SUM(H2:H16)` | 330,918 |
| Turnover | Sum of turnover | `=SUM(I2:I16)` | 12,562,394,220 |
| Open interest | Last reported value | `=J16` | 2,915,008 |

The strategy receives this bar through `on_15min_bar()` when the backtest processes the completed 09:14 minute. The label is 09:00. The close becomes known at the end of that minute, 09:15.

## Trading breaks

On the same morning, **row 76 is 10:14 and row 77 is 10:30**. Compare the three bars labelled 10:00.

| Window | CSV rows used | Minutes present | Close | Completed minute that triggers delivery |
| --- | --- | ---: | ---: | --- |
| `[10:00, 10:15)` | 62–76 | 15 | 3811.3197 | 10:14 |
| `[10:00, 10:30)` | 62–76 | 15 | 3811.3197 | 10:30 |
| `[10:00, 11:00)` | 62–106 | 45 | 3811.5221 | 10:59 |

The 15-minute and 30-minute bars use **exactly the same rows**. Their prices and volumes match. The 30-minute window has no 10:29 minute, so Workbench delivers it when replay reaches the next available minute, labelled 10:30. The 10:30 row represents the completed minute `[10:30, 10:31)`. Its close of **3813.3127** belongs to the next window.

The hourly bar combines 15 minutes before the break and 30 after it. If you instead count 60 observations from 10:00, you reach the 11:14 minute (row 121) and get **3813.5988**. That calculation covers a different span of time.

## Missing minutes

The [sample data notes](../data/README.md#data-source) explain why the file omits the 09:01 row on 6 August 2019. The 09:00 quarter hour uses **14 rows** (132,197–132,210) and closes at **3669.6203**. The 09:15 close of 3668.5331 stays in the next window.

| Situation | What the strategy receives |
| --- | --- |
| An interior minute is missing | A bar built from the available rows. Workbench inserts no replacement price. |
| The final minute is missing | The bar for that window once replay reaches the first available minute in a later window. |
| The entire window is empty | No bar and no callback for that window. |
| Replay ends before the window closes | No final callback for the pending window. |

A gap alone cannot tell you whether trading paused or a record was lost. Check the session schedule and the data source before interpreting a short bar.

## Callback timing

A callback is the strategy method that receives a completed bar. The standard callbacks deliver each completed window once. When several periods close on the same input, the longest period runs first. The source minute runs last.

For example, the completed **10:59** minute on 2 January triggers these methods in order.

`on_1hour_bar()` → `on_30min_bar()` → `on_15min_bar()` → `on_5min_bar()` → `on_3min_bar()` → `on_bar()`

Workbench updates each period’s indicator history immediately before its callback. Inside `on_15min_bar()`, the hourly close is already **3811.5221**. The latest one-minute close in `self.ta` is still **3810.6569** from 10:58. By the time `on_bar()` runs, the one-minute series includes 10:59.

**To test a different rule**, your strategy can count incoming minutes in `on_bar()` and keep its own series. The built-in hourly callback and hourly indicators in `self.ta` continue to use clock hours.

---

[See a strategy use these callbacks →](https://github.com/quantatier-apps/community/discussions/26)

Related reading · [Input Bar Intervals and Strategy Callback Timing](https://github.com/quantatier-apps/community/discussions/29) · [Import and Verify Historical Market Data](../user_guide/data_to_bars.md)
