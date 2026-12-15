# Your first CSV backtest

**Quanta Workbench Community** · [Download the RB sample CSV](https://github.com/quantatier-apps/community/raw/refs/heads/main/docs/workbench/examples/rb2505_synthetic_1m.csv) · [Preview the rows](rb2505_synthetic_1m.csv)

How much would an extra half point of slippage cost over 45 one-contract fills? Use this exercise to check your answer against the backtest report.

The file contains **synthetic prices** created for this tutorial. The RB label is illustrative. The prices and schedule do not represent historical exchange data. You can inspect the CSV in a spreadsheet without installing anything. The desktop steps require [preview access](../README.md#early-access) and work offline without a broker account or gateway.

## Check the file

The first close is **3,509.00** and the last is **3,698.40**. Excluding the header, there are **1,920 rows** from 2 January through 14 February 2025. Each of the 32 weekdays contains one hour of data, from 09:00 through 09:59 UTC.

Expect **31 gaps** between those 32 blocks. Each block contains 60 consecutive minutes. Leave the gaps in place for this exercise.

## Import the CSV

1. Open **Data Manager → Import CSV → Choose CSV…** and select `rb2505_synthetic_1m.csv`.
2. Check the preview and enter the values below. Use a dedicated symbol because importing matching bars overwrites them.

   | Field | Value |
   | --- | --- |
   | Symbol | `RBDEMO` |
   | Exchange | `SHFE` |
   | Interval | `1 minute` |
   | Source time zone | `UTC` |

3. Select **Import**. Confirm that 1,920 bars were imported, then choose **Backtest With These Bars**.

## Run the backtest

Check these fields in **Run setup**. The example uses a 10-bar moving average and a 20-bar moving average.

| Field | Value |
| --- | --- |
| Strategy | `DoubleMaStrategy` |
| Contract | `RBDEMO.SHFE` |
| Interval | `1 minute` |
| From / To | `2025-01-02` / `2025-02-14` |
| Commission rate | `0.0001` (0.01%) |
| Slippage | `0.5` |
| Contract size | `10` |
| Price tick | `1` |
| Initial capital | `1000000` |
| Strategy parameters (JSON) | `{"fast_window": 10, "slow_window": 20}` |

Choose **Run Backtest**. Record **Simulated fills** and **Ending equity**. Then change only **Slippage** to `1` and run again.

## Check the difference

| Slippage | Simulated fills | Ending equity |
| ---: | ---: | ---: |
| 0.5 | 45 | 1,009,629.03 |
| 1.0 | 45 | 1,009,404.03 |

The second run ends **225.00 lower**. Each fill is for one contract, so the extra cost is `45 × (1.0 − 0.5) × 10 = 225`. Use **Download trades** to check the quantities. With a different strategy, add up the traded quantities before applying the same calculation.

These are reference results from an offline development run using UTC. If your figures differ, check the bar count, date range, time zone and strategy settings first. The figures illustrate simulated costs and do not predict investment returns.

[Workbench overview](../README.md) · [Daily and hourly examples](../check_a_backtest.md) · [File checksums](../SHA256SUMS) · [Report a problem](../../../SUPPORT.md#workbench-preview)
