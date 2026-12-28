<sub>[Workbench Documentation](../README.md) / [U07 · Reading Reports](../README.md#reading-reports)</sub>

# U07A · Match a simulated fill to the closing position

Your report shows **one simulated fill** and **two contracts** at the end of the day. Use the two CSV exports to check whether a second execution is missing.

Start with the [U01A · 75-bar baseline](../one_fill.md#run-the-baseline) for 9 January 2026 with slippage set to 1. Use the two files you saved in `slippage_1`. If you have only the report, [save both tables](save_report.md) before running anything else.

## Read the execution row

Open the trades CSV in a spreadsheet. Find `demo01.LOCAL` in the `contract` column. Keep the time zone offset when reading `datetime`.

| Columns | Expected values | What they tell you |
| --- | --- | --- |
| `datetime`, `price` | 10:00, 107 | When the simulator filled the order and at what price |
| `direction`, `offset` | LONG, OPEN | The fill opened a long position |
| `volume` | 2 | Both contracts changed hands in this one execution |

Count the rows below the header. This example has one. For an order filled in parts, [T01C · One order, two fills](https://github.com/quantatier-apps/community/discussions/23) shows how to count the executions.

## Check what stayed open

In **Daily results**, find 9 January. Compare the screen with the same row in the daily CSV.

| On screen | CSV column | Expected |
| --- | --- | ---: |
| Fills | `trade_count` | 1 |
| Opening position | `start_pos` | 0 |
| Closing position | `end_pos` | 2 |

The position reconciles. It started flat, gained two contracts and had no closing fill. The daily file also gives a `close_price` of 105. This price values the open position at the end of the sample. You should find no sale at 105 in the trades file.

If your closing position is zero, check for a closing trade and confirm both files came from the same run.

---

**Next → [Plot the fill against minute prices](../charts/price_context.md)**

[All chapters](../README.md#all-chapters) · [U07 · Reading Reports](../README.md#reading-reports) · [Start here](../README.md)

Related guides · [U06A · Run five days for U07B](../backtests/run_range.md#five-days)
