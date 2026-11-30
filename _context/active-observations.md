---
id: context-active-observations
title: 活跃观察任务看板
updated: 2026-11-30T17:46:00+08:00
---

# 活跃观察任务看板（Active Observations）

> Agent 在日常对话中若捕捉到与下列任务相关的线索，应主动提示用户：“这是否可以记为 `[[任务名]]` 的一条新样本？”

| 任务卡片 | 观察目标 | 推荐记录方式 | 样本进度 | 下次检查 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *（待通过 `/observe` 新建英语学习观察任务）* | — | — | — | — | — |

## 状态说明
- `observing`：持续采集中，尚不足以总结规律
- `ready-to-synthesize`：样本已达 `min_samples`，等待用户触发或确认提炼
- `completed`：已沉淀至 `06-wiki/` 并归档
