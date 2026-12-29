<p align="right"><strong>GitHub 首页</strong> · <a href="GETTING_STARTED_zh.md">快速上手</a> · <a href="https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html">Showcase</a>　|　<a href="README.md">English</a> · <strong>简体中文</strong></p>

<a id="quanta-workbench-community"></a>
<h1 align="center">
  <img src="assets/quantatier-header-q-corner-v1.1r2.png" alt="" width="64"><br>
  Quanta Workbench
</h1>

<p align="center">
  在 Quantatier 的桌面研究环境中回测 Python 策略，逐笔核对模拟成交。
</p>

<p align="center">
  <strong>社区版</strong> · 免费邀请试用 · Ubuntu 22.04 LTS (amd64)
</p>

| [个人用户](#getting-started) | [研究团队 ↗](https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html#custom) |
| :--- | :--- |
| 用示例数据完成第一次回测，也可以在安装前先[手算一笔模拟成交](docs/workbench/user_guide/one_fill.md#explain-the-fill)。 | 了解研究团队如何将 Workbench 用于行情准备、策略验证和绩效复核。 |
| **[开始使用](GETTING_STARTED_zh.md)** · [申请试用](GETTING_STARTED_zh.md#early-access) · [用户指南](https://github.com/quantatier-apps/community/discussions/1) | **[查看完整方案 ↗](https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html#custom)** · [部署与集成 ↗](https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html#integration) |

[![Quanta Workbench 在 Ubuntu 上展示 1,000 个模拟交易日的策略设置、权益与回撤曲线、月度收益和交易成本。](docs/workbench/user_guide/screens/long_report.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/long_report.png)

<p align="center">
  <strong>社区版回测</strong> · 1,000 个交易日 · 400,000 根合成 K 线<br>
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/long_report.png">查看原图</a> &nbsp;·&nbsp;
  <a href="docs/workbench/user_guide/backtests/run_range.md#long-run">复现这份报告</a> &nbsp;·&nbsp;
  <a href="#solution-overview">社区版研究流程</a>
</p>

<a id="solution-overview"></a>

<a id="community-research-workflow"></a>

## 社区版研究流程

绿色区域是社区版的本地研究工作区。你可以导入历史行情，检验 Python 策略，核对模拟成交与每日盈亏，再根据结果调整假设。实盘下单与券商对账由工作区外的交易系统处理。

[![社区版研究架构。数据供应商提供行情，研究人员在工作台完成回测与绩效分析，导出结果供复核。](docs/workbench/research_workflow_zh.png)](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow_zh.png)

<p align="center">
  <a href="https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow_zh.png">查看完整架构图</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README_zh.md#community-overview">社区版资料索引</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README_zh.md#data-import-export">数据导入与导出</a> &nbsp;·&nbsp;
  <a href="docs/workbench/README_zh.md#reproducing-a-backtest">复现一次回测</a><br>
  <sub>制图 · xiang chen</sub>
</p>

<a id="business-inquiries"></a>

### 业务咨询

如需定制，可先了解[部署与集成方案](https://quantatier-apps.github.io/qtstrategy-showcase/index_ZH.html#integration)，或发送邮件至 [qtstrategy_web@foxmail.com](mailto:qtstrategy_web@foxmail.com)。请勿在邮件中包含私有数据、策略代码或登录凭据。

---

<a id="start-with-workbench"></a>
<a id="start-here"></a>
<a id="your-first-backtest"></a>
<a id="getting-started"></a>
<a id="第一次回测"></a>

## 快速上手

[打开五步指南 →](GETTING_STARTED_zh.md)　用示例行情跑一次回测，在报告里核对第一笔成交。

[![五步完成一次可复现的回测。核对行情、载入策略、模拟成交、查看回测表现、复核结果。](docs/workbench/getting_started_steps_zh.png)](GETTING_STARTED_zh.md)

[申请试用](GETTING_STARTED_zh.md#early-access) · [安装社区版](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal) · [首次回测](GETTING_STARTED_zh.md#run-your-first-backtest)

<a id="community-guides"></a>
<a id="workbench-documentation"></a>
<a id="documentation--articles"></a>

<a id="documentation"></a>

## 使用文档

| [U · 用户指南](https://github.com/quantatier-apps/community/discussions/1) | [T · 技术文章](https://github.com/quantatier-apps/community/discussions/11) |
| --- | --- |
| 导入行情，测试交易规则，读懂报告并复现回测。 | 了解 K 线时间、订单成交和回测成本计算。 |
| [按任务查看 →](docs/workbench/user_guide/README.md) | [按主题查看 →](docs/workbench/engineering/README.md) |

<a id="quick-reference"></a>

<details>
<summary>展开全部九类操作指南（正文为英文）</summary>

[首次回测步骤](GETTING_STARTED_zh.md) · [历史行情](docs/workbench/data/README.md)

**[安装与设置](docs/workbench/user_guide/README.md#installation-and-setup)**

- [在 Ubuntu 上安装 Quanta Workbench 社区版](docs/workbench/user_guide/setup/install_community.md)
- [找到策略、行情和导出结果](docs/workbench/user_guide/setup/workspace_files.md)
- [备份工作区并验证升级](docs/workbench/user_guide/setup/upgrade_check.md)

**[快速入门](docs/workbench/user_guide/README.md#getting-started)**

- [使用示例数据完成第一次回测](docs/workbench/user_guide/one_fill.md)
- [导入并核对历史行情](docs/workbench/user_guide/data_to_bars.md)
- [跨交易休市时段追踪一笔模拟成交](docs/workbench/user_guide/first_backtest.md)

**[市场数据](docs/workbench/user_guide/README.md#market-data)**

- [选择数据源](docs/workbench/user_guide/provider_setup.md) · [核对已保存的行情](docs/workbench/user_guide/data_to_bars.md#3-check-the-stored-rows)
- [从 Massive 下载股票日线](docs/workbench/user_guide/massive.md)
- [从 Alpaca 下载股票一分钟行情](docs/workbench/user_guide/alpaca.md)
- [无需配置 Datafeed 即可导入 CSV](docs/workbench/user_guide/datafeed_settings.md)

**[策略开发](docs/workbench/user_guide/README.md#strategy-development)**

- [创建 Python 策略的工作副本](docs/workbench/user_guide/strategy/strategy_copy.md)
- [检查临界值附近的入场条件](docs/workbench/user_guide/strategy/entry_check.md)
- [排查策略没有成交的原因](docs/workbench/user_guide/strategy/debug_strategy.md)

**[回测](docs/workbench/user_guide/README.md#running-backtests)**

- [选择合约、K 线周期和日期范围](docs/workbench/user_guide/backtests/run_range.md)
- [设置手续费、滑点和合约参数](docs/workbench/user_guide/backtests/cost_inputs.md)
- [核对已完成回测所用的参数](docs/workbench/user_guide/backtests/run_checks.md)

**[回测报告](docs/workbench/user_guide/README.md#reading-reports)**

- [核对模拟成交与期末持仓](docs/workbench/user_guide/reports/reconcile_fill.md)
- [核对净收益率与最大回撤](docs/workbench/user_guide/reports/read_metrics.md)
- [导出成交及每日结果并记录回测参数](docs/workbench/user_guide/reports/save_report.md)

**[图表与可视化](docs/workbench/user_guide/README.md#charts-and-visualization)**

- [追踪无成交日的权益变化](docs/workbench/user_guide/charts/equity_curve.md)
- [找出回撤和恢复区间](docs/workbench/user_guide/charts/drawdown_path.md)
- [在电子表格中把模拟成交标在分钟行情上](docs/workbench/user_guide/charts/price_context.md)

**[研究流程](docs/workbench/user_guide/README.md#research-workflow)**

- [记录回测输入与结果](docs/workbench/user_guide/research/run_record.md)
- [调整手续费后重新验证基准回测](docs/workbench/user_guide/research/repeat_run.md)
- [整理可供独立复现的回测资料](docs/workbench/user_guide/research/research_review.md)

**[问题排查](docs/workbench/user_guide/README.md#workbench-answers)**

- [解决策略列表为空的问题](docs/workbench/user_guide/answers/empty_strategy_list.md)
- [找回导入 CSV 后未显示的历史行情](docs/workbench/user_guide/answers/find_my_bars.md)
- [定位两次回测结果的差异](docs/workbench/user_guide/answers/compare_runs.md)

[返回指南目录](#workbench-documentation)

[Ubuntu 安装命令](docs/workbench/user_guide/setup/install_community.md#install-the-deb-in-terminal) · [比较滑点成本](docs/workbench/user_guide/one_fill.md#keep-the-evidence-and-change-one-number) · [五日回测](docs/workbench/user_guide/backtests/run_range.md#five-days) · [五日报告](docs/workbench/user_guide/screens/five_day_report.png)

</details>

<a id="updates-and-releases"></a>
<a id="help-and-feedback"></a>
<a id="community"></a>

<a id="updates-and-support"></a>

## 动态与支持

[产品动态与更新](https://github.com/quantatier-apps/community/discussions/31) · [练习文件](DOWNLOADS.md#workbench) · [获取帮助](SUPPORT.md#workbench-preview)

[搜索已有问题](https://github.com/quantatier-apps/community/issues) 或[提交新问题](https://github.com/quantatier-apps/community/issues/new/choose)。请勿在公开帖子中披露密码、API 密钥、账户信息或私有策略。

<a id="products"></a>

<details>
<summary>更多 Workbench 资料</summary>

- [使用文档](docs/README_zh.md) · [桌面截图](docs/workbench/welcome.png) · [指南更新](docs/workbench/guide_changes.md)
- [官方讨论区](https://github.com/quantatier-apps/community/discussions) · [支持](SUPPORT.md) · [参与社区](CONTRIBUTING.md)

</details>

<details>
<summary>第三方项目与致谢</summary>

<a id="third-party-projects"></a>

## 第三方项目

Quantatier 产品可能使用或集成第三方项目。各项目的权利归原权利人所有，遵循各自的许可条款。相关声明和许可信息随对应版本提供。

<a id="libraries-and-frameworks"></a>

### 库与框架

Quantatier 开发中使用的库与框架包括 [PySide6](https://doc.qt.io/qtforpython/)、[pyqtgraph](https://www.pyqtgraph.org/)、[NumPy](https://numpy.org/)、[pandas](https://pandas.pydata.org/)、[vn.py](https://github.com/vnpy/vnpy)、[Vue](https://vuejs.org/) 和 [Element Plus](https://element-plus.org/)。感谢这些项目的作者和贡献者。

<a id="references-and-future-exploration"></a>

### 参考与未来探索

我们还从量化社区的其他项目中获得启发，包括 [vectorbt](https://github.com/polakowo/vectorbt)、[Zipline](https://github.com/quantopian/zipline) 和微软的 [Qlib](https://github.com/microsoft/qlib)。目前尚未集成这些项目。列出它们不代表任何背书或合作关系。

感谢这些项目的作者和贡献者。

</details>

<a id="about-quantatier"></a>
<a id="quantatier"></a>

---

**Quantatier** · Quanta Workbench 社区版 · [署名与条款](docs/workbench/README_zh.md#design-and-credits) · [业务咨询](#business-inquiries)
