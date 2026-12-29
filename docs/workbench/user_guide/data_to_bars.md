<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [Getting Started](README.md#getting-started)</sub>

<a id="check-your-data-before-the-first-backtest"></a>

# U [Getting Started] Import and Verify Historical Market Data

**Community 0.1.12 · Ubuntu desktop preview**

Use a local file for one instrument and one interval. You can complete the import offline without a broker connection or an API key. At the end, compare a saved bar with the same row in your file.

## 1. Choose the file

1. Keep your original CSV. In a working copy, check the [six required columns](../data/README.md#read-the-csv-format) and rename headers if necessary.
2. Write down the instrument, exchange, interval and source time zone. For minute bars, check whether the timestamp marks the start or end of the minute.
3. Record any price or contract roll adjustments so you can compare the same series later.

If you need a file, [try 75 fictional bars](one_fill.md) or [get free stock data](provider_setup.md). The two free data examples check the import. Use the 75-bar practice file for the first strategy run.

Open **Quanta → Welcome → Import Market Data**. Check the two time zones before comparing a minute in your file with the one on screen.

| Where to look | What it means |
| --- | --- |
| **Data Manager → Data time zone** | Workbench displays minute bars and selects backtest dates in this time zone. Leave it as shown. |
| **Import CSV → Source time zone** | Enter the time zone used for timestamps in your file. For example, use `UTC` if the file records the New York open on 9 January 2026 as 14:30 UTC. |

### Prepare your own CSV

In **Import CSV**, choose **Download CSV Template**. Replace the sample rows with your own data. Save the file as UTF-8 with commas between fields. This synthetic example shows the six required columns.

```csv
datetime,open,high,low,close,volume
2026-01-09 09:30:00,100,102,99,101,12
2026-01-09 09:31:00,101,103,100,102,18
```

Use unique timestamps in ascending order. Open and close must fall between low and high. Volume must be nonnegative. Omitted `turnover` and `open_interest` columns are stored as zero. If the file includes `symbol` or `exchange`, match the spelling and case on the form.

Two rows are enough to check the file format. A strategy that needs a longer price history will need more rows.

## 2. Preview, then import

1. Choose **View CSV** and open the file. This previews up to 50 data rows without importing them. Check the header, first timestamp and decimal places. Return to the **Data Manager** tab.
2. Look in **Data Inventory** for the same instrument and interval. **An import replaces stored bars with matching timestamps for that series.** Preserve both original files if you plan to compare two sources. If your desired series already matches, [check the stored rows](#3-check-the-stored-rows) without importing again.
3. Choose **Import CSV → Choose CSV…** and select the file again. Pick the row below that matches your file.

| File | Symbol and exchange | Interval | Source time zone |
| --- | --- | --- | --- |
| Your own CSV | As recorded by your source | Match the file | The clock used in the file |
| [Massive](massive.md) | `AAPL`, `NASDAQ` | 1 day | `America/New_York` for session dates, if prompted |
| [Alpaca](alpaca.md) | `AAPL`, `NASDAQ` | 1 minute | `UTC` for this export |
| [One day](one_fill.md) | `demo01`, `LOCAL` | 1 minute | Match **Data time zone** |
| [Five days](backtests/run_range.md#five-days) | `demo05`, `LOCAL` | 1 minute | Match **Data time zone** |
| [1,000 sessions](backtests/run_range.md#long-run) | `demo99`, `LOCAL` | 1 minute | Match **Data time zone** |

The three [practice files](../data/README.md#choose-a-practice-file) use fictional prices. Enter the symbol alone in **Symbol** and select **LOCAL** in **Exchange**. In Backtest Manager, use the full contract name, such as `demo01.LOCAL`.

Click **Import** once. Compare the imported count with your CSV, excluding the header. The count includes replacements. It can differ from the increase in your inventory.

Workbench saves the imported bars on your computer. You can [reuse them after reopening Workbench](setup/workspace_files.md).

## 3. Check the stored rows

1. Close the import dialog. Choose **Refresh** in **Data Manager**. Expand **Data Inventory**, then your interval and exchange. Select the instrument.
2. In **Historical Bars**, confirm the stored range covers your file. Choose one date, set **Start date** and **End date** to that day and select **View Bars**. The terminal shows up to 128 bars per page. Click in the terminal. Scroll to see more rows on this page. Press **Page Down** or **Page Up** to change pages.
3. Compare a timestamp, close and volume with the original row. Check daily bars by trading date. For minute bars compare the same instant in **Data time zone**. On 9 January 2026, 14:30 UTC is 09:30 in New York and 22:30 in Shanghai.

[Missing rows](answers/find_my_bars.md) covers common mistakes. [Time zones and trading days](../technical_reference/time_zones_and_trading_days.md) explains dates that cross midnight.

<details>
<summary>Optional check for readers following the 2018 historical case</summary>

The [historical trading break example](first_backtest.md) used `rb99.SHFE`. See the [source notes](../data/README.md#data-source) for the original series. This guide does not distribute the price file. With matching minute bars and `Asia/Shanghai` shown under **Data time zone**, 2 January 2018 had 345 rows. The first page showed `1–128 / 345`. The first and last minute labels were 09:00 and 22:59. The 11:29 row was followed by 13:30. Check breaks against the trading schedule before treating them as gaps.

</details>

<details>
<summary>The count or date looks wrong</summary>

- **Only 50 rows visible** — check whether you are looking at **View CSV**. Use **View Bars** to see the stored rows.
- **File rejected** — inspect the error in **Logs**, then check the named row or column in the original file. For a repeated local hour during a daylight saving change, use timestamps with explicit numeric UTC offsets.
- **Extra bars** — an import leaves existing timestamps outside the file in place. Check both dates and whether you had already imported that series from another source.

</details>

## 4. Open the backtest

If the file has the interval and history your strategy needs, select **Quanta → Welcome → Run a Backtest**. Use the exact instrument and interval you checked. If you’re following [Trace a simulated fill across a trading break](first_backtest.md), check the dates again before you run it.

If the import confirmation is still open, **Backtest With These Bars** transfers the imported series and its full date range. Narrow the dates for a one-day test. Click **Run Backtest** and wait for **Backtest completed** in **Logs** before reading the report. This shortcut is available for minute, hourly and daily imports.

## Can I download directly from a provider?

Community 0.1.12 has no built-in connection to Massive or Alpaca. [Get daily or minute bars](provider_setup.md) outside Workbench and import the CSV. [The Datafeed and CSV guide](datafeed_settings.md) shows where to use your API keys.

---

**Next → [Check the settings for your next run](backtests/run_checks.md)**

[All chapters](README.md#all-chapters) · [Getting Started](README.md#getting-started) · [Start here](README.md)

Related guides · [Optional historical case](first_backtest.md) · [Locate imported bars](answers/find_my_bars.md) · [Get help with an import](../../../SUPPORT.md#workbench-preview)

Related reading · [Bar Aggregation and Time Boundaries](../technical_reference/bar_construction.md)
