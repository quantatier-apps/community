<sub>[Workbench Documentation](../README.md) / [U04 · Installation & Setup](../README.md#installation-and-setup)</sub>

# U04A · Install Community and open your first workspace

The first useful check after installation is simple. Can you open the data and backtest forms without connecting a broker or downloading prices? This walkthrough covers the **Community 0.1.12 desktop preview** on Ubuntu.

## Check your invitation and computer

The preview is available [by invitation](../../README.md#early-access). The documentation repository contains practice files. Your invitation supplies the installation instructions. If you only have the CSV, you can still work through [U01A · Explain the fill](../one_fill.md#explain-the-fill) on paper.

The package targets **Ubuntu 22.04 LTS on amd64**. The preview was checked in an isolated Ubuntu 22.04.5 environment. Check the OS version and processor architecture in your system information. If your invitation covers a different build or platform, follow its instructions.

## Open the installed application

1. For the invited 0.1.12 build, open `quanta_workbench_community_0.1.12_amd64.deb` with Ubuntu’s software installer. Check the name and version. Choose **Install** and follow the system prompts.
2. Launch **Quanta Workbench Community** from the applications menu. You may see two prompts at once.
3. If **Do you trust the authors of the files in this folder?** appears, check the folder in **Explorer**. Workbench can run code from it. For your own empty **strategies** folder or files you have reviewed and trust, choose **Trust Folder & Continue**. If the folder or its contents are unfamiliar, choose **Cancel** and check them first.
4. In **Account**, choose **Skip** to use local tools. You can complete the CSV exercise without registering or supplying a market data key.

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
