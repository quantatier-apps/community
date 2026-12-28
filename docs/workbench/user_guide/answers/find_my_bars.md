<sub>[Workbench Documentation](../README.md) / [U02 · Workbench Answers](../README.md#workbench-answers)</sub>

<a id="i-opened-my-csv-where-are-the-rest-of-my-bars"></a>

# U02B · I opened my CSV. Where are the rest of my bars?

**Seeing only 50 rows?** In Community 0.1.12, **View CSV** previews up to 50 rows without importing the file.

To see what Workbench saved, open **Data Manager → Data Inventory** and select your instrument. In **Historical Bars**, set both dates and choose **View Bars**. You can do this again after reopening Workbench.

| What you see | What to do |
| --- | --- |
| Only a CSV preview | Return to **Data Manager**. Check **Data Inventory** before using **Import CSV**. Importing replaces bars with matching timestamps in the same series. |
| Import complete, no visible series | Close the confirmation, then choose **Refresh**. Expand the interval and exchange. Check the spelling and case of the symbol. |
| The series exists, but the date looks empty | Compare **Data time zone** with the source clock. Check the first and last stored timestamps, then set both dates and choose **View Bars**. |
| A page of 128 bars | Click inside **Historical Bars**. Scroll within a page and press **Page Down** or **Page Up** to switch pages. The five-day example shows 1–128, 129–256 and 257–375. |
| The backtest selected too many days | **Backtest With These Bars** copies the full imported date range. Set **From** and **To** to the day you want to test, then choose **Run Backtest**. |

## Match the file to the exercise

| File | Expected check |
| --- | --- |
| [U01A · 75 invented minutes](../one_fill.md) | `demo01.LOCAL`, 9 January 2026, 09:00–10:14 when **Source time zone** matches **Data time zone**. |
| [U06A · Five invented days](../backtests/run_range.md#five-days) | `demo05.LOCAL`, 12–16 January 2026. Expect 375 minutes across five days, 75 per day. |
| [U06A · 1,000 simulated sessions](../backtests/run_range.md#long-run) | `demo99.LOCAL`, 3 January 2022 to 31 October 2025. Expect 400,000 minutes in **Data Inventory** and 400 on any one weekday. |
| [U01B · Your own export](../data_to_bars.md#3-check-the-stored-rows) | Match the interval, first and last timestamps, then compare the close and volume of one row. |
| [U01C · Historical case](../first_backtest.md) | `rb99.SHFE`, 345 minutes on 2 January 2018 in Shanghai time. The original demonstration used 427,664 rows. Your count depends on your export. |

For real prices, set **Source time zone** to the time zone of the file. If **Data time zone** differs, compare the same instant. For example, 09:00 in Shanghai is 01:00 UTC on that date. A difference in the displayed hour alone is no reason to import again.

---

**Next → [Verify your import](../data_to_bars.md)**

[All chapters](../README.md#all-chapters) · [U02 · Workbench Answers](../README.md#workbench-answers) · [Start here](../README.md)

Related guides · [U02A · Why is my strategy list empty?](empty_strategy_list.md) · [U02C · Why did my backtest change?](compare_runs.md) · [T04B · Check a date across midnight](../../technical_reference/time_zones_and_trading_days.md)
