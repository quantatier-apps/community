<sub>[Workbench Documentation](../README.md) / [U02 · Workbench Answers](../README.md#workbench-answers)</sub>

<a id="why-is-my-strategy-list-empty"></a>

# U02A · Why is my strategy list empty?

**A fresh Community 0.1.12 installation starts with no strategies.** Importing prices adds data. The strategy list fills when Workbench loads a saved strategy file.

## I have just installed Workbench

1. Get the [complete practice strategy in U01A](../one_fill.md#prepare-the-example). Follow [Load the strategy](../one_fill.md#load-the-strategy) to put one reviewed copy in **Explorer → strategies** (normally `~/strategies`).
2. Check for `moving_average_threshold_strategy.py`. If you just pasted the example and pressed **Ctrl+S**, look for `my_strategy.py`. After checking the contents, use **F2** in Explorer to rename that file if the target name is free. Keep only one copy of the example class.
3. Quit and reopen Workbench. Choose **Quanta → Welcome → Run a Backtest**. Look for **MovingAverageThresholdStrategy** in **Run setup → Strategy**. [Continue with the 75 bars](../one_fill.md#check-the-data-before-running).

The list shows class names. Even an empty folder can produce a **Strategy files loaded** log entry. Finding the class in the list confirms it is available.

## I saved the file already

Check the folder, the `.py` extension and **Logs** after restarting. If the log names a line in your file, compare that section with the complete example. The short excerpts in the later tutorials need the rest of the file.

Looking for **DoubleMaStrategy** from the older screenshots? That exercise requires a separate file. You can complete [U01A · Your first backtest](../one_fill.md#check-the-data-before-running) with the example above.

---

**Next → [Resume the exercise and check your data](../one_fill.md#check-the-data-before-running)**

[All chapters](../README.md#all-chapters) · [U02 · Workbench Answers](../README.md#workbench-answers) · [Start here](../README.md)

Related guides · [U02B · Where are my bars?](find_my_bars.md) · [Get help](../../../../SUPPORT.md#workbench-preview)
