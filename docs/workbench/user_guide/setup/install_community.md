<sub>[Workbench Documentation](../README.md) / [U04 · Installation & Setup](../README.md#installation-and-setup)</sub>

# U04A · Install Community and open your first workspace

**Community 0.1.12** · Ubuntu 22.04 LTS · amd64

[Before you start](#check-your-invitation-and-computer) · [Install in Terminal](#install-the-deb-in-terminal) · [Open Workbench](#open-the-installed-application)

## Check your invitation and computer

Get the `.deb` file through your [Workbench invitation](../../README.md#early-access). GitHub hosts the [practice files](../one_fill.md#prepare-the-example). If you only have the CSV, you can [check the example on paper](../one_fill.md#explain-the-fill) while you wait for the installer.

This guide covers **Ubuntu 22.04 LTS on amd64** (64-bit Intel or AMD). The preview was checked in an isolated Ubuntu 22.04.5 environment. You need permission to install software and may need an internet connection for dependencies. If your invitation specifies a different build or platform, follow its instructions.

## Install the .deb in Terminal

> **Double-clicking opens Archive Manager or nothing happens?** Leave the `.deb` file as it is. You can install it directly from Terminal.

### 1. Open the folder containing the installer

In **Files**, open **Downloads**, **Desktop** or the folder where you saved `quanta_workbench_community_0.1.12_amd64.deb`. Right-click **empty space in that folder** and choose **Open in Terminal**.

### 2. Install Workbench

Copy the command below. In Terminal, press **Ctrl+Shift+V** to paste, then **Enter** to run it. Keep the `./` before the filename so Ubuntu looks in this folder.

```bash
sudo apt install ./quanta_workbench_community_0.1.12_amd64.deb
```

If prompted, type your Ubuntu password and press **Enter**. No characters appear as you type. Review the package list. If Ubuntu asks whether to continue, press **Y** and **Enter**. Wait for the command prompt to return.

### 3. Check the installed version

Run this command in the same window.

```bash
dpkg-query -W -f='${Status} ${Version}\n' quanta-workbench-community
```

**Expected result** · `install ok installed 0.1.12`

<details>
<summary>Can't find the file or the Open in Terminal menu?</summary>

If the menu is missing, press **Ctrl+Alt+T** to open Terminal. For a file in Downloads, run `cd "$(xdg-user-dir DOWNLOAD)"`. For a file on the desktop, run `cd "$(xdg-user-dir DESKTOP)"`.

If you see **Unsupported file** or **No such file or directory**, run `ls -1 *.deb` to list installers in this folder. Check the filename and version against your invitation. If the browser added a suffix such as `(1)`, type `sudo apt install` followed by a space, drag the correct file from **Files** into Terminal and press **Enter**.

</details>

## Open the installed application

Press the **Super** key (often marked with the Windows logo), search for **Quanta Workbench Community** and open it. You can also launch it from Terminal as your normal user, without `sudo`.

```bash
quanta-workbench-community
```

You may see two prompts at once.

1. If **Do you trust the authors of the files in this folder?** appears, check the folder in **Explorer**. Workbench can run code from it. For your own empty **strategies** folder or files you have reviewed and trust, choose **Trust Folder & Continue**. If the folder or its contents are unfamiliar, choose **Cancel** and check them first.
2. If **Account** appears, choose **Skip** to use local tools. You can complete the CSV exercise without registering or supplying a market data key.

<details>
<summary>See the folder prompt in front of Account</summary>

![The folder trust dialog has focus while the Account menu with Skip is visible behind it.](../screens/workspace_trust.png)

</details>

Choose **Quanta → Welcome** if an editor opens. Select **Import Market Data** and find **Data Inventory**. Return to **Welcome**, choose **Run a Backtest** and find **Run setup**.

## Recognize a fresh installation

An empty inventory and an empty strategy selector are expected on a new profile. You may see **Strategy files loaded** in **Logs** while the form says **No strategy classes were loaded**. Check the **Strategy** list to see which strategies are available. If the application or either form fails to open, note the last step you reached, your OS and the package version for [preview support](../../../../SUPPORT.md#workbench-preview).

[U01A · Your first backtest](../one_fill.md) includes both the complete strategy and 75 minutes of practice prices.

---

**Next → [Run your first backtest](../one_fill.md)**

[All chapters](../README.md#all-chapters) · [U04 · Installation & Setup](../README.md#installation-and-setup) · [Start here](../README.md)

Related guides · [U04B · Find your files](workspace_files.md)
