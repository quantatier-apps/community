<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [U03 · Market Data](README.md#market-data)</sub>

# Choose your market data

**Community 0.1.12 · Ubuntu desktop preview**

**Here for your first backtest?** [Use the two files in U01A](one_fill.md#prepare-the-example). You can check your first fill without opening a data account or converting a file.

| What you have or need | Start here | What to check |
| --- | --- | --- |
| Your own prices | [U01B · Import your CSV](data_to_bars.md) | Symbol, interval and time zone |
| US stock daily bars | [U03A · Massive Stocks Basic](massive.md) | Five completed sessions for AAPL |
| US stock minute bars | [U03B · Alpaca Paper](alpaca.md) | Ten opening minutes on IEX |

**Using Massive or Alpaca?** Each example uses your own free account, an external API client to request prices and a local table editor to convert the JSON response to CSV. In Community 0.1.12, use **Import CSV** for these providers. Leave **Settings → Datafeed** unchanged.

[U03C · Where do I enter my API keys?](datafeed_settings.md)

| In the provider response | In the CSV |
| --- | --- |
| `t` | `datetime` after the time conversion in the provider guide |
| `o`, `h`, `l`, `c`, `v` | `open`, `high`, `low`, `close`, `volume` in that order |

Use these short samples to check prices and dates. To reproduce the first simulated buy, use the [75-minute example](one_fill.md).

## CSV checklist

1. Use one instrument and one interval per file. Save it as UTF-8 with the columns `datetime,open,high,low,close,volume`.
2. Open **Data Manager → View CSV**. Check the first timestamp and price. This previews up to 50 rows without importing them.
3. Check **Data Inventory** first. An import replaces bars with the same symbol, exchange, interval and timestamp.
4. Choose **Import CSV → Choose CSV…**. Select the file again, enter its symbol, exchange, interval and **Source time zone**, then choose **Import**.
5. Close the confirmation and select the instrument in **Data Inventory**. In **Historical Bars**, set the dates and choose **View Bars**. Compare one close and volume with the original, allowing for the **Data time zone** shown on screen.

[See the CSV template and import steps](data_to_bars.md) · [Try the 75-bar practice file](one_fill.md)

[All chapters](README.md#all-chapters) · [Start here](README.md)
