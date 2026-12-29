<sub>[首页](../../README_zh.md) / [使用文档](../README_zh.md)　·　[English](README.md) · 简体中文</sub>

<a id="quanta-workbench-community"></a>
<a id="how-workbench-works"></a>
<a id="community-overview"></a>

# 社区版资料索引

[社区版架构](../../README_zh.md#solution-overview) · [查看原图](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_workflow_zh.png) · [研究团队分工图](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/research_responsibilities.png)

<a id="early-access"></a>
<a id="get-started"></a>
<a id="开始使用"></a>

**[快速上手](../../GETTING_STARTED_zh.md)**　·　[申请试用](../../GETTING_STARTED_zh.md#early-access)　·　[安装社区版](user_guide/setup/install_community.md)　·　[第一次回测](../../GETTING_STARTED_zh.md#run-your-first-backtest)

<a id="research-workflow"></a>
<a id="回测案例"></a>
<a id="same-fill-different-costs"></a>
<a id="同一笔成交不同的成本"></a>

**成交案例**　[手算一笔成交](user_guide/one_fill.md#explain-the-fill) · [比较两次滑点成本](user_guide/one_fill.md#keep-the-evidence-and-change-one-number) · [手续费与滑点的计算原理](https://github.com/quantatier-apps/community/discussions/22)

[回测算例图](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/community_research.png) · [成交表截图](https://raw.githubusercontent.com/quantatier-apps/community/main/docs/workbench/user_guide/screens/practice_trade.png) · [首次回测操作指南](user_guide/one_fill.md)

<a id="integration"></a>
<a id="data-import--export"></a>
<a id="data-import-export"></a>
<a id="数据导入与导出"></a>

**数据与结果**　[CSV 格式](data/README.md#read-the-csv-format) · [导入行情](user_guide/data_to_bars.md) · [导出成交及每日结果](user_guide/reports/save_report.md#save-each-table-separately)

<a id="team-review"></a>
<a id="reproducing-a-backtest"></a>
<a id="复现一次回测"></a>

**复现回测**　[空白记录表](user_guide/research/run_record.txt) · [填写示例](user_guide/research/run_record.md) · [复现基准回测](user_guide/research/repeat_run.md) · [排查差异](user_guide/answers/compare_runs.md) · [独立复核](user_guide/research/research_review.md)

<a id="reading-series"></a>
<a id="documentation-resources"></a>
<a id="documentation--resources"></a>
<a id="community-and-feedback"></a>

[U · 用户指南](https://github.com/quantatier-apps/community/discussions/1)　·　[T · 技术文章](https://github.com/quantatier-apps/community/discussions/11)　·　[提交问题](https://github.com/quantatier-apps/community/issues/new/choose)　·　[更新公告](https://github.com/quantatier-apps/community/discussions/31)

<a id="strategy-essentials"></a>
<a id="technical-reference"></a>
<a id="further-reading"></a>

<details>
<summary>更多指南与帮助</summary>

- **首笔成交**　[核对行情](user_guide/one_fill.md#check-the-data-before-running) · [载入策略](user_guide/one_fill.md#load-the-strategy) · [运行基准回测](user_guide/one_fill.md#run-the-baseline) · [核对期末盈亏](user_guide/reports/reconcile_fill.md)
- **行情**　[检查 CSV](user_guide/data_to_bars.md) · [免费数据源](user_guide/provider_setup.md) · [供应商密钥](user_guide/datafeed_settings.md) · [重新找到已导入的行情](user_guide/setup/workspace_files.md)
- **策略**　[策略列表为空](user_guide/answers/empty_strategy_list.md) · [复制策略](user_guide/strategy/strategy_copy.md) · [修改开仓规则](user_guide/strategy/entry_check.md)
- **报告**　[五日回测](user_guide/backtests/run_range.md#five-days) · [读懂指标](user_guide/reports/read_metrics.md) · [查看回撤](user_guide/charts/drawdown_path.md)
- **参考**　[全部指南](user_guide/README.md) · [工程专题](engineering/README.md) · [计算说明](technical_reference/README.md) · [指南更新](guide_changes.md)
- **求助**　[排查问题](user_guide/README.md#workbench-answers) · [准备问题描述](../../SUPPORT.md#workbench-preview) · [报告问题](https://github.com/quantatier-apps/community/issues/new?template=01_problem_report.yml)。请勿在公开帖子中透露私密信息。

[首页](../../README_zh.md) · [快速上手](../../GETTING_STARTED_zh.md) · [试用申请](../../GETTING_STARTED_zh.md#early-access) · [文档目录](../README_zh.md) · [回到顶部](#quanta-workbench-community)

</details>

<a id="design-and-credits"></a>

---

<sub>© 2026 xiang chen · Quantatier　 [许可](COPYRIGHT.txt) · [第三方声明](THIRD_PARTY_NOTICES.md) · [文件校验](SHA256SUMS)</sub>

<details>
<summary>设计署名与使用许可</summary>

xiang chen 设计了 Workbench 的应用架构和研究流程，完成桌面集成、界面和报告布局。Quanta Workbench 的原创部分为闭源软件，保留所有权利。第三方组件遵循各自的版权与许可。

xiang chen，*Quanta Workbench Community*，Quantatier，2026。[申请使用许可](../../README_zh.md#business-inquiries)

</details>
