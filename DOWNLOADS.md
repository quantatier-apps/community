<sub>[Home](README.md) · [How Workbench Works](docs/workbench/README.md#how-workbench-works) · [User Guides](docs/workbench/user_guide/README.md) · [Technical Articles](docs/workbench/engineering/README.md)</sub>

# Downloads

[Workbench preview and practice files](#workbench) · [Darwin installer](#darwin)

## Workbench

**Community preview** · Ubuntu 22.04 LTS · amd64

| What you need | Where to start |
| --- | --- |
| Workbench installer | [Request an invitation](docs/workbench/README.md#early-access). There is no public installer yet. |
| Ubuntu installation steps | [Install your `.deb` file in Terminal](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal) |
| First trade · 75 bars | [demo01_LOCAL_1m.csv](docs/workbench/data/demo01_LOCAL_1m.csv) · [Run one day](docs/workbench/user_guide/one_fill.md) |
| Drawdown and recovery · 375 bars | [demo05_LOCAL_1m.csv](docs/workbench/data/demo05_LOCAL_1m.csv) · [Run five days](docs/workbench/user_guide/backtests/run_range.md#five-days) |
| Longer test · 400,000 bars | [demo99_LOCAL_1m.csv](docs/workbench/data/demo99_LOCAL_1m.csv) (26.2 MB) · [Run 1,000 sessions](docs/workbench/user_guide/backtests/run_range.md#long-run) |

Open a CSV and choose **Download raw file**. GitHub may skip the preview for the largest file. All three contain synthetic one-minute bars. Use **LOCAL** as the exchange in Data Manager.

The installers below are for **Darwin**. You can [run the first Workbench exercise](docs/workbench/user_guide/one_fill.md) offline without a broker connection.

[U · User Guides](docs/workbench/user_guide/README.md) · [File format](docs/workbench/data/README.md#read-the-csv-format) · [Use your own CSV or get free stock bars](docs/workbench/user_guide/provider_setup.md)

## [Darwin](https://github.com/quantatier-apps/community/releases/download/darwin-v0.21.5/quantadarwin_client_0.21.5_macos_arm64.dmg)

For **Apple Silicon Macs running macOS 15 or later**.

Desktop application · 0.21.5 · DMG · [SHA-256](https://github.com/quantatier-apps/community/releases/download/darwin-v0.21.5/quantadarwin_client_0.21.5_macos_arm64.dmg.sha256) · [Release notes](https://github.com/quantatier-apps/community/releases/tag/darwin-v0.21.5)

### Install Darwin

Download the DMG and its SHA-256 file into the same folder. In Terminal, run `shasum -a 256 -c quantadarwin_client_0.21.5_macos_arm64.dmg.sha256` from that folder. Open the DMG, drag Darwin into Applications, and open it once. This build is unsigned and unnotarized. macOS may show a security warning or block launch.

### Apps in Darwin

#### [Backtest](docs/darwin/local-backtesting.md)

Included with Darwin.

#### [Backtest Pro](https://github.com/quantatier-apps/community/releases/download/backtest-pro-v0.5.2/quantadarwin_ctabacktester_plus-0.5.2-cp310-cp310-macosx_15_0_arm64.whl)

Optional app · 0.5.2 · Wheel · [SHA-256](https://github.com/quantatier-apps/community/releases/download/backtest-pro-v0.5.2/quantadarwin_ctabacktester_plus-0.5.2-cp310-cp310-macosx_15_0_arm64.whl.sha256) · [Release notes](https://github.com/quantatier-apps/community/releases/tag/backtest-pro-v0.5.2)

##### Install Backtest Pro

Requires **Darwin 0.21.5 or 0.21.4**, an Apple Silicon Mac, and **macOS 15 or later**. Darwin supplies the runtime dependencies, including `psutil`.

**Darwin 0.21.5** · Download the wheel and its SHA-256 file. After verifying the download, open **Application center → Install from File** and select the `.whl`. Darwin installs it into its own Python environment and refreshes the app list.

<details>
<summary>Terminal installation for Darwin 0.21.4</summary>

1. Install Darwin 0.21.4 and open it once to update its local Python environment. Quit Darwin.
2. Save the wheel and its SHA-256 file from the links above into Downloads.
3. Run these commands in Terminal:

```bash
cd "$HOME/Downloads" &&
shasum -a 256 -c quantadarwin_ctabacktester_plus-0.5.2-cp310-cp310-macosx_15_0_arm64.whl.sha256 &&
"$HOME/Library/Application Support/QuantaDarwin Preview/runtime/bin/python3.10" \
  -I -B -m pip --isolated install --no-index --only-binary=:all: \
  ./quantadarwin_ctabacktester_plus-0.5.2-cp310-cp310-macosx_15_0_arm64.whl &&
"$HOME/Library/Application Support/QuantaDarwin Preview/runtime/bin/python3.10" \
  -I -B -m pip --isolated check
```

</details>

In Darwin, choose **Application center → Backtest Pro → Enable**. An active Cloud connection and a valid Backtest Pro entitlement are required. Opening Backtest Pro takes you to Cloud Tasks.

## Release history and help

[All GitHub Releases](https://github.com/quantatier-apps/community/releases) · [Local backtesting](docs/darwin/local-backtesting.md) · [Backtest Pro guide](docs/darwin/cta-backtester-plus.md) · [Ask a question or report a problem](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml)
