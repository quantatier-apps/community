<sub>[Workbench Documentation](../README.md) / [U07 · Reading Reports](../README.md#reading-reports)</sub>

# U07B · Check net return and maximum drawdown

A backtest can finish with a gain after losing more than that gain along the way. Open **Backtest report** for [U06A · Run the five-day example](../backtests/run_range.md#five-days). Use the [U07C · Daily CSV](save_report.md) for all five days. If you stopped on Thursday, restore **To** to 16 January and choose **Run Backtest** again.

## Check net return against initial capital

Expand **Run assumptions and metric definitions**. For `demo05.LOCAL` from 12 to 16 January 2026, confirm **Initial capital** of 1,000,000. Find the final `balance` in the CSV and compare it with **Ending equity**, allowing for display rounding.

| Check | Calculation | Result |
| --- | --- | ---: |
| Gain over the run | 1,000,159.786 − 1,000,000 | 159.786 |
| Net return | 159.786 ÷ 1,000,000 × 100 | +0.0159786% |

The **Monthly returns** tile can round this gain to **0.0%**. Use **Net return** or the daily CSV to check small changes. The closing balance already includes commission and slippage. Deducting either cost again would understate the gain.

## Check drawdown against the peak

Read the daily rows in date order. The `highlevel` column starts from initial capital and tracks the highest closing balance reached so far. Find the most negative `ddpercent` in the file. On 14 January, the balance was 999,959.786 and the running peak was 1,000,119.786.

| Check | Calculation | Result |
| --- | --- | ---: |
| Decline from the peak | 999,959.786 − 1,000,119.786 | −160 |
| Percentage drawdown | −160 ÷ 1,000,119.786 × 100 | ≈ −0.0159981% |

Compare the second value with **Max drawdown**. The two checks use different starting amounts. A drawdown measured at daily closes can miss a deeper fall within the day.

## Count observations before interpreting the result

This exercise gives five daily returns. The [U01A · 75-bar baseline](../one_fill.md) gives only one. A single day cannot establish how much returns vary across days. Even the five-day sample is too short to draw a reliable conclusion from the annualized **Sharpe ratio**. Use these runs to check the calculations.

---

**Next → [Trace the loss on Wednesday](../charts/equity_curve.md)**

[All chapters](../README.md#all-chapters) · [U07 · Reading Reports](../README.md#reading-reports) · [Start here](../README.md)

Related guides · [U07C · Save both tables](save_report.md)
