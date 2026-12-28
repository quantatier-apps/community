<sub>[Workbench Documentation](../README.md) / [U08 · Charts & Visualization](../README.md#charts-and-visualization)</sub>

# U08C · Plot a simulated fill against minute prices

The [U01A · 75-minute exercise](../one_fill.md) produces a buy at 107 after a signal at 108. Put both prices on a chart to see which minute each belongs to. The Workbench report plots account equity at daily closes. For this price chart, use a local spreadsheet.

## Match the two files

1. Use the `slippage_1` trade export for the one-day run. If that report is still open, choose **Download trades ↓**. Find the `demo01.LOCAL` row for 9 January 2026. Check the time, price and volume. Expect **10:00, 107, two contracts**.
2. Open a copy of the [sample CSV](../../data/demo01_LOCAL_1m.csv). Leave the original untouched. In U01A you matched **Source time zone** to **Data time zone**, so you can compare the times directly. For other files, check the time zone in the trade export first.
3. In a new sheet, copy columns **C** (minute start) and **G** (close) for rows 59–64, counting the header as row 1. The six minutes run from 09:57 through 10:02. Label the columns **Minute** and **Close**. Add **Fill** and **Reference**.

## Mark the decision and the fill

Enter the following points. Leave the other marker cells empty.

| Minute | Close | Fill | Reference |
| --- | ---: | ---: | ---: |
| 09:59 | 108 | | |
| 10:00 | 107 | 107 | 104 |

The reference uses the two completed half-hour closes at cells **G31** and **G61** in the original file. Their average is **(100 + 108) ÷ 2 = 104**. Place it at 10:00, when the second half hour is complete.

Select all six minutes. Insert a line chart with **Minute** on the horizontal axis. Show **Close** as a line, **Fill** as a large circle and **Reference** as a diamond. Set missing values to gaps. The circle should sit on the close line at 107.

The 09:59 minute finished at 10:00. Its close of 108 cleared the reference by four points. The next minute opened at 107. In this example the opening and closing prices happen to match. Use the trade export for the actual simulated fill price.

---

**Next → [Record this run](../research/run_record.md)**

[All chapters](../README.md#all-chapters) · [U08 · Charts & Visualization](../README.md#charts-and-visualization) · [Start here](../README.md)

Related guides · [U08B · Follow the recovery](drawdown_path.md)
