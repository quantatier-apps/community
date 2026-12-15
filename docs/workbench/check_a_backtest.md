# Check a backtest without installing Workbench

[Quanta Workbench Community](README.md) · Synthetic data · Two independent simulations

Start with a single trading day, then check a drawdown across several months. You can open each file on GitHub or download the raw CSV for a spreadsheet. No account with a broker or data provider is needed.

| Example | Price history | Simulated fills | Daily results |
| --- | --- | --- | --- |
| [Position reversal](#daily-example) | [265 daily bars](samples/daily/prices.csv) | [19 fills](samples/daily/fills.csv) | [265 rows](samples/daily/ledger.csv) |
| [Drawdown](#hourly-example) | [4,176 hourly bars](samples/hourly/prices.csv) | [389 fills](samples/hourly/fills.csv) | [522 rows](samples/hourly/ledger.csv) |

Keep each row’s files together. The dates and prices come from synthetic series. The instrument labels do not identify actual exchange prices. The two runs use different starting balances and cost assumptions.

## Daily example

**Two buys. One contract left.**

1. In the [fills](samples/daily/fills.csv), find `trade_id` 1. The strategy opened a short position of one contract on 10 June 2025.
2. On 2 July, find fills 2 and 3. Both are buys at 104.89. The `offset` column shows which one closed the short.
3. Find 2 July in the [ledger](samples/daily/ledger.csv). Compare `start_pos`, `trade_count` and `end_pos` with the table below.

| Event | Quantity change | Position after event |
| --- | ---: | ---: |
| Start of 2 July | 0 | −1 |
| Fill 2 · LONG / CLOSE | +1 | 0 |
| Fill 3 · LONG / OPEN | +1 | +1 |

The [price file](samples/daily/prices.csv) shows a close of **104.84** on 2 July. With a multiplier of one and no costs, the new long lost **0.05** by the close. The existing short closed at the previous close of 104.89. Equity moved from 999,993.95 to **999,993.90**.

Match daily records by calendar date. The input uses a 15:00 timestamp and the exported daily fills use midnight as a date label. These labels do not tell you what time a real order would have traded.

[See the trade screenshot](README.md#follow-a-position-reversal)

## Hourly example

**How long did the largest drawdown last?**

Open the [hourly run’s daily ledger](samples/hourly/ledger.csv). Find the most negative value in `ddpercent`. Read the `balance` for that date and compare it with the previous peak in `highlevel`. Then find the first later date when the closing balance reached or exceeded that peak.

| Milestone | Date | Closing balance |
| --- | --- | ---: |
| Peak | 5 Aug 2025 | 118,881.50 |
| Trough | 25 Sep 2025 | 113,621.23 |
| Recovered | 4 Nov 2025 | 119,056.41 |

The drawdown is `100 × (balance / highlevel − 1)`, or **−4.425%** at the trough. Recovery took **91 calendar days** from peak to recovery. The `ddpercent` column is already in percentage points.

[Compare with the report](README.md#read-the-drawdown) · [See the input data](README.md#check-the-inputs)

## Check every closing balance

Both examples use a double moving average strategy with 10 and 20 bars and a price increment of 0.01. The hourly run was selected for its rising equity curve. Neither example measures live performance.

| Assumption | Daily | Hourly |
| --- | ---: | ---: |
| Initial balance | 1,000,000 | 100,000 |
| Contract multiplier | 1 | 30 |
| Commission on turnover | 0 | 0.01% |
| Slippage in price units per fill of one contract | 0 | 0.05 |
| Final balance, rounded | 999,948.52 | 118,752.78 |

For these examples, start flat. Use the final price bar of each date for the close. Match the dates as printed, without converting to your local time zone.

- For each date, count the fills and match `trade_count`. Include dates with no fills.
- For the position held overnight, calculate `start_pos × (close − previous close) × multiplier`. For each fill that day, add `signed quantity × (close − fill price) × multiplier`. Use positive quantities for buys and negative quantities for sells.
- Deduct commission and slippage. For each fill, commission equals price × quantity × multiplier × commission rate. Slippage equals quantity × multiplier × slippage per unit. Use absolute quantities for both costs.
- Add the net change to yesterday’s balance. Compare each result with `balance` before rounding. The last row includes the value of any open position at the close.

This checks the accounting given the exported fills. It cannot establish whether the strategy should have generated those fills.

If a result differs, check the [file hashes](SHA256SUMS) and [tell us the first date that differs](../../SUPPORT.md#workbench-preview). Use only these synthetic examples.

Want to run a backtest on your own desktop? [Request a Workbench invitation](README.md#early-access).

[Back to Workbench](README.md) · [Credits and terms](README.md#design-and-credits)
