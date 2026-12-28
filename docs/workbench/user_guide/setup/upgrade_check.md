<sub>[Workbench Documentation](../README.md) / [U04 · Installation & Setup](../README.md#installation-and-setup)</sub>

# U04C · Check your work before and after an upgrade

Use this checklist when you receive a new installer. First check whether you can reproduce a familiar result. Keep a small reference run alongside your own research so you can tell a missing file from a change in behaviour.

## Before replacing the application

1. Record the installed version. Run [U01A · The 75-minute example](../one_fill.md) with slippage **1**. Export the trades and daily results to a folder labelled with the old version. Write down the run settings and the **Data time zone** shown in **Data Manager**.
2. Save your work and quit Workbench. In Ubuntu **Files**, open **Home** and press **Ctrl+H** to show hidden files. On a default installation, copy the entire `.qtworkbench` and `strategies` folders to a private backup location. Include source CSVs and exports stored elsewhere.
3. Open the backup location. Confirm that both folders were copied and that you can read your saved result tables. Keep the backup outside the installation and active data folders. It can contain private settings.

## When you receive a newer build

Use the replacement package and upgrade instructions supplied with the invitation. Keep the original backup intact. This preview has no public update schedule.

Reopen under the same Ubuntu user account. Check the application version, confirm the strategy class loads and [find the original 75 bars in Data Manager](workspace_files.md#try-reopening-without-importing-again). Run the exercise with the recorded settings and save the new exports separately.

| Check | Reference result |
| --- | --- |
| First execution | 10:00, two contracts at 107 |
| Closing position | 2 |
| Net P&L | −60.214 in the daily export |

If a check fails, preserve both results. Record the earliest difference before changing files or reimporting prices. For [support](../../../../SUPPORT.md#workbench-preview), include both versions and the step that failed. Keep the backup private.

---

**Next → [Make a working copy](../strategy/strategy_copy.md)**

[All chapters](../README.md#all-chapters) · [U04 · Installation & Setup](../README.md#installation-and-setup) · [Start here](../README.md)

Related guides · [U04B · Locate your files](workspace_files.md)
