<sub>[Workbench Documentation](../README.md) / [U04 · Installation & Setup](../README.md#installation-and-setup)</sub>

# U04C · Check your work before and after an upgrade

Use this checklist when you receive a new installer. First check whether you can reproduce a familiar result. Keep a small reference run alongside your own research so you can tell a missing file from a change in behaviour.

## Before replacing the application

1. Record the installed version. Run [U01A · The 75-minute example](../one_fill.md) with slippage **1**. Export the trades and daily results to a folder labelled with the old version. Write down the settings and database time zone.
2. Save your editor buffers and quit Workbench. In your file manager, show hidden files. On the default Ubuntu setup, make private backup copies of the entire `~/.qtworkbench` and `~/strategies` folders. Include source CSVs and exports stored elsewhere.
3. Open the backup location. Check that the strategy and database files are present and that you can read your saved result tables. Keep the backup outside the installation and active data folders. It can contain private settings.

## When you receive a newer build

Use the replacement package and upgrade instructions supplied with the invitation. Keep the original backup intact. This preview has no public update schedule.

Reopen under the same Ubuntu user account. Check the application version, confirm the strategy class loads and query the original 75 rows. Run the exercise with the recorded settings and save the new exports separately.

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
