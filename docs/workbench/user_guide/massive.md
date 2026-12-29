<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [Market Data](README.md#market-data)</sub>

<a id="download-daily-stock-bars-from-massive"></a>

# U [Market Data] Download Daily Stock Data from Massive

**Community 0.1.12 · Free US stock daily bars**

Get five completed AAPL sessions with [Massive Stocks Basic](https://massive.com/pricing?product=stocks). The free plan lists two years of history and five requests per minute. Pick a completed week inside that window.

You’ll request data outside Workbench and import a CSV. If you just want to run a strategy, [the first backtest guide includes the files you need](one_fill.md#prepare-the-example).

[Use your Massive API key outside Workbench](datafeed_settings.md)

## 1. Set up a free account

Sign up for Stocks Basic and find [your API key](https://massive.com/dashboard/keys). In an external API client, save it as a private variable. Use [Bearer authentication](https://massive.com/docs/rest/quickstart) and keep the key out of Workbench and your CSV.

## 2. Request five daily bars

Send a `GET` request to [Custom Bars](https://massive.com/docs/rest/stocks/aggregates/custom-bars) with these settings. Replace `YOUR_KEY` with the private variable.

| Setting | Value |
| --- | --- |
| URL | `https://api.massive.com/v2/aggs/ticker/AAPL/range/1/day/2026-01-05/2026-01-09` |
| Header | `Authorization: Bearer YOUR_KEY` |
| Query parameters | `adjusted=false` and `sort=asc` |

Check that `ticker` is `AAPL`, `adjusted` is `false` and `results` contains five bars. If the response reports a limit, check the dates and your request allowance before saving a file.

## 3. Save the CSV and check a close

1. In a local JSON table editor, expand `results` to one row per day. Keep `t,o,h,l,c,v` in that order.
2. Convert `t` from Unix milliseconds to the trading date in `America/New_York`. Write the date as `YYYY-MM-DD 00:00:00`. Rename the columns to `datetime,open,high,low,close,volume` and export a UTF-8 CSV.
3. [Import your CSV](data_to_bars.md) with `AAPL`, `NASDAQ` and **1 day**. Choose `America/New_York` if prompted. In **Historical Bars**, check 5–9 January 2026 and compare the final close with `c` on the last row.

This short sample checks the import. The first strategy needs two completed half hours. Use the [75 one-minute bars in the first backtest](one_fill.md) to reproduce the fill.

---

**Next → [Import and verify your CSV](data_to_bars.md)**

[All chapters](README.md#all-chapters) · [Market Data](README.md#market-data) · [Start here](README.md)

Related guides · [Choose a data source](provider_setup.md) · [Historical Market Data](../data/README.md)
