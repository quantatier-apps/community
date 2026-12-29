<sub>[GitHub 首页](README_zh.md) · **快速上手** · [Showcase](https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html)　|　[使用文档](docs/README_zh.md)　·　[English](GETTING_STARTED.md) · 简体中文</sub>

<a id="get-started-with-quanta-workbench"></a>

# Workbench 快速上手

用现成的 Python 策略和 75 根合成的 1 分钟 K 线跑一次回测，核对一笔模拟成交和当天的盈亏。无需写代码或注册行情账户。

[申请试用](#early-access) · [安装社区版](docs/workbench/user_guide/setup/install_community.md) · [运行第一次回测](#run-your-first-backtest)

<details>
<summary>展开五步操作流程图</summary>

[![五步完成一次可复现的回测。核对行情、载入策略、模拟成交、查看回测表现、复核结果。](docs/workbench/getting_started_steps_zh.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/getting_started_steps_zh.png)

<sub>[查看完整流程图](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/getting_started_steps_zh.png) · [查看回测算例（英文）](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/community_research.png)</sub>

</details>

<a id="start-with-quanta-workbench"></a>
<a id="choose-where-to-begin"></a>
<a id="early-access"></a>

## 从哪里开始

**社区版 0.1.12** 支持 Ubuntu 22.04 LTS（amd64），目前免费邀请试用，安装包暂未公开下载。

| 你现在的情况 | 下一步 |
| --- | --- |
| 想先了解结果 | 安装前即可在浏览器里[手算这笔成交](docs/workbench/user_guide/one_fill.md#explain-the-fill)。 |
| 有 Ubuntu 电脑 | [申请免费试用](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)。邮件里写明操作系统和一个想验证的研究问题。 |
| <a id="install-community"></a>已拿到安装包 | [在终端中安装 .deb 文件](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal)，然后打开 Workbench。 |
| 已打开工作区 | [获取示例策略和行情文件](docs/workbench/user_guide/one_fill.md#prepare-the-example)。 |

<details>
<summary>如何核实试用邀请</summary>

请勿在邮件中发送账户信息、私有策略或行情数据。邀请和下载链接仅限本人使用，可以分享[公开指南](docs/workbench/user_guide/README.md)。

收到来源不明的安装包时，请先[核实邀请](mailto:qtstrategy_web@foxmail.com?subject=Verify%20a%20Workbench%20invitation)再打开。[文件校验值](docs/workbench/SHA256SUMS)仅涵盖公开材料。

[![社区版试用邀请](docs/workbench/early_access.jpg)](mailto:qtstrategy_web@foxmail.com?subject=Quanta%20Workbench%20Community%20-%20Early%20Access)

</details>

<a id="run-your-first-backtest"></a>

## 运行第一次回测

先[下载示例策略和行情](docs/workbench/user_guide/one_fill.md#prepare-the-example)，具体设置见[分步操作指南（英文）](docs/workbench/user_guide/one_fill.md)。如果 **Data Inventory** 里已有 `demo01.LOCAL`，请先核对原有行情。导入会覆盖对应时段内时间戳相同的 K 线。

| 操作 | 如何确认结果 |
| --- | --- |
| 1 · [核对行情](docs/workbench/user_guide/one_fill.md#check-the-data-before-running) | 在 **Data Manager** 中确认 `demo01.LOCAL` 在 2026 年 1 月 9 日有 75 根一分钟 K 线。 |
| 2 · [载入策略](docs/workbench/user_guide/one_fill.md#load-the-strategy) | 检查 Python 文件后放入 **strategies** 文件夹。重新打开 Workbench，选择 **MovingAverageThresholdStrategy**。 |
| 3 · [运行回测](docs/workbench/user_guide/one_fill.md#run-the-baseline) | 滑点设为 1。**Trades** 中只有一笔成交，10:00 以 107 买入两手。 |
| 4 · [核对并导出结果](docs/workbench/user_guide/reports/save_report.md#save-each-table-separately) | 净盈亏在界面上显示为 **−60.21**，每日结果 CSV 中为 **−60.214**。下次运行前分别保存 **Trades** 和 **Daily results**。 |
| 5 · [复现基准回测](docs/workbench/user_guide/answers/compare_runs.md#start-with-one-baseline) | 保持行情和设置不变，再跑一次。核对成交和每日盈亏是否与第一次一致。 |

请将原始行情、策略和[回测设置](docs/workbench/user_guide/research/run_record.md)与导出结果一起保存。仅凭结果 CSV 无法重新打开交互式报告。

<a id="what-to-try-next"></a>

## 接下来可以试什么

- [只改滑点，对比两次回测报告](docs/workbench/user_guide/one_fill.md#keep-the-evidence-and-change-one-number)。
- [运行五日回测](docs/workbench/user_guide/backtests/run_range.md#five-days)，再[查看回撤](docs/workbench/user_guide/charts/drawdown_path.md)。
- [换一份更长的练习数据](DOWNLOADS.md#workbench)、[检查自己的 CSV](docs/workbench/user_guide/data_to_bars.md)，或[选择数据源](docs/workbench/user_guide/provider_setup.md)。

<a id="if-you-get-stuck"></a>

## 遇到问题怎么办

先[排查常见问题](docs/workbench/user_guide/README.md#workbench-answers)，也可以[通过 Issues 提交问题](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml)。请注明版本和首次出现差异的步骤。提交前查看[哪些信息可以公开](SUPPORT.md)。

[用户指南](https://github.com/quantatier-apps/community/discussions/1) · [技术文章](https://github.com/quantatier-apps/community/discussions/11) · [更新公告](https://github.com/quantatier-apps/community/discussions/31)
