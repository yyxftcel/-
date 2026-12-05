# 仓库探查报告与 PR 分析工具集

本仓库存放 WorkBuddy 生成的 GitHub 仓库探查报告与 Pull Request 分析脚本。

## 内容

- `linux仓库结构说明.md` — torvalds/linux 顶层与核心子目录结构说明（基于 GitHub API 实时抓取）
- `react_pr_report.md` / `react_pr_report_v2.md` — facebook/react 开放 PR 报告（按更新时间倒序，含标题/作者/变更规模）
- `fetch_pr_details.py` / `resume_pr_details.py` / `finish_pr_details.py` — PR 变更规模并发补全脚本
- `gen_pr_report.py` / `gen_pr_report_v2.py` — 报告 Markdown 生成脚本
- `react_prs.json` / `react_prs_full.json` / `pr_one.json` / `prs_raw.json` / `repo_meta.json` — 原始数据快照

## 说明

- `react_pr_report_v2.md` 为最新版报告；`react_prs_full.json` 为补全后的 PR 数据。
- `linux/` 为未完成的浅克隆目录，未纳入版本控制，也未打包上传。
