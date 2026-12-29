<sub>[Workbench Community](../README.md) / [Documentation](README.md) / [Market Data](README.md#market-data)</sub>

<a id="download-one-minute-stock-bars-from-alpaca"></a>

# U [Market Data] Download One-Minute Stock Data from Alpaca

**Community 0.1.12 · Free US stock minute bars**

Use a free [Alpaca paper account](https://docs.alpaca.markets/us/docs/paper-trading) for the opening ten minutes of AAPL on 9 January 2026. The example uses trades from IEX. Its volume can differ from a chart covering all US exchanges.

You’ll request data outside Workbench and import a CSV. If you just want to run a strategy, [the first backtest guide includes the files you need](one_fill.md#prepare-the-example).

[Use your Alpaca API keys outside Workbench](datafeed_settings.md)

## 1. Set up a paper account

Open the [Alpaca dashboard](https://app.alpaca.markets/), select **Paper** and generate a key ID and secret together. Save both as private variables in an external API client. Set the [authentication headers](https://docs.alpaca.markets/us/docs/about-market-data-api) `APCA-API-KEY-ID` and `APCA-API-SECRET-KEY` to those values. Keep both out of Workbench and your CSV.

## 2. Request one-minute bars

Send a `GET` request to `https://data.alpaca.markets/v2/stocks/bars` with these [historical bars parameters](https://docs.alpaca.markets/us/reference/stockbars).

| Parameter | Value |
| --- | --- |
| `symbols` / `timeframe` | `AAPL` / `1Min` |
| `start` | `2026-01-09T14:30:00Z` |
| `end` | `2026-01-09T14:39:59Z` |
| `feed` / `adjustment` / `sort` | `iex` / `raw` / `asc` |

## 3. Save the CSV and check a minute

1. In a local JSON table editor, expand `bars.AAPL` into rows. Map `t,o,h,l,c,v` to `datetime,open,high,low,close,volume`.
2. Keep the timestamps in UTC. Write `2026-01-09T14:30:00Z` as `2026-01-09 14:30:00`. Export a UTF-8 CSV.
3. [Import your CSV](data_to_bars.md) with `AAPL`, `NASDAQ`, **1 minute** and `UTC`. In **Historical Bars** look for up to ten rows from 14:30 to 14:39 UTC. With **Data time zone** set to New York, the first minute reads 09:30. With Shanghai it reads 22:30 on this date. Compare the close and volume with the same [IEX feed](https://docs.alpaca.markets/us/docs/market-data-faq).

This short sample checks the import. The first strategy needs two completed half hours. Use the [75 one-minute bars in the first backtest](one_fill.md) to reproduce the fill.

---

**Next → [Import and verify your CSV](data_to_bars.md)**

[All chapters](README.md#all-chapters) · [Market Data](README.md#market-data) · [Start here](README.md)

Related guides · [Choose a data source](provider_setup.md) · [Historical Market Data](../data/README.md)
