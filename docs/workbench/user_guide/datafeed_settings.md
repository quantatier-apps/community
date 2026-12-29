<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [Market Data](README.md#market-data)</sub>

# U [Market Data] Import CSV Files Without Configuring Datafeed

**For CSV imports in Community 0.1.12, leave Quanta → Settings → Datafeed unchanged.** You can close Settings and go straight to **Data Manager**. If you already have a CSV, [skip to the import steps](#import-your-csv).

The Ubuntu preview shows the Datafeed form, but it has no built-in connection to Alpaca or Massive. Use your provider credentials in the app you use to request prices. Workbench only needs the resulting CSV.

<a id="community-0112"></a>

## Where do my keys go?

| Source | What to enter outside Workbench | Follow the example |
| --- | --- | --- |
| Alpaca Paper | In your API client, set the header `APCA-API-KEY-ID` to your paper Key ID and `APCA-API-SECRET-KEY` to the matching Secret Key. | [Get AAPL minute bars from IEX](alpaca.md) |
| Massive | In your API client, select **Bearer Token** and enter your Massive API key. | [Get five AAPL daily bars](massive.md) |
| Your own CSV or a practice file | No account or key is needed to import a file. | [Check the columns](data_to_bars.md#prepare-your-own-csv) |

Keep keys private. Leave them out of CSV files, screenshots and support messages.

## Import your CSV

1. Choose **Quanta → Welcome → Import Market Data**. In **Data Manager**, choose **View CSV** and check the first timestamp and close. This only previews the file.
2. Return to **Data Manager** and check **Data Inventory**. Importing replaces bars with the same symbol, exchange, interval and timestamp. If the rows already match, [use the saved bars](data_to_bars.md#3-check-the-stored-rows).
3. Choose **Import CSV → Choose CSV…** and select the file again. These settings match the exports in [the Massive guide](massive.md) and [the Alpaca guide](alpaca.md).

| CSV file | Symbol | Exchange | Interval | Source time zone |
| --- | --- | --- | --- | --- |
| Massive example | `AAPL` | `NASDAQ` | 1 day | `America/New_York` if prompted |
| Alpaca example | `AAPL` | `NASDAQ` | 1 minute | `UTC` |
| Your own file | Your symbol | Its exchange | Your bar interval | The time zone of the timestamps in your file |

Choose **Import**, check the row count and close the confirmation. Select the instrument in **Data Inventory**. In **Historical Bars**, set the dates and choose **View Bars**.

## Check one price

- **Massive** · Match the close and volume on 9 January 2026 to the last row of your daily CSV.
- **Alpaca** · Match the first minute on 9 January 2026. If **Data time zone** shows `America/New_York`, look for **09:30** on screen and **14:30 UTC** in the file. Compare the close and volume.

These short samples check that your import worked. For a complete backtest, [use the 75-minute practice file and strategy](one_fill.md#prepare-the-example).

---

**Next → [Check your imported bars](data_to_bars.md#3-check-the-stored-rows)**

[All chapters](README.md#all-chapters) · [Market Data](README.md#market-data) · [Choose a source](provider_setup.md) · [Missing bars](answers/find_my_bars.md)

Provider references · [Alpaca API keys](https://docs.alpaca.markets/us/docs/getting-started-with-alpaca-market-data) · [Massive authentication](https://massive.com/docs/rest/quickstart)
