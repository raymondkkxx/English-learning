# 快捷触发指令表 (`capture-commands`)

在和 Agent 对话时，可直接输入以下指令（或用自然语言描述意图），Agent 将自动加载对应 `05-skills/` 剧本执行：

| 指令 | 对应剧本 | 典型用法 | 效果 |
| :--- | :--- | :--- | :--- |
| `/capture <URL/文件/文本>` | `collect-external.md` | `/capture https://...` | 抓取内容 -> 去水提炼 + 保留原文引用 -> 写入 `00-inbox/_staging/` 并登记待审 |
| `/photo` | `mine-tacit.md` (模式 B) | `/photo 刚刚开会时...` | 进入“诚实摄影师”模式，只助记客观画面与心理活动，阻止过早拔高总结 |
| `/voice` | `mine-tacit.md` (模式 A) | `/voice` 或发送音频 | 先给口述切入提示；收到音频后备份归档 + 输出忠实逐字稿与线索 |
| `/interview [主题]` | `mine-tacit.md` (模式 D) | `/interview 为什么我刚才拒绝了...` | 发起 1~3 轮具体画面级追问，挖出模糊直觉并整理为原则草稿 |
| `/observe <观察目标>` | `observation-tracker.md` | `/observe 社交中何时容易过度妥协` | 协商观察维度与低摩擦记录方式，创建 `observation-task` 卡片并纳入看板 |
| `/recall <当前困境>` | `recall-and-review.md` | `/recall 要不要接这个外包` | 检索 `_context/` 与 `06-wiki/`，调出相关历史踩坑与个人决策原则 |
| `/review [周/月]` | `recall-and-review.md` | `/review 本周` | 扫描近期 `daily/` 与 `_staging/`，提炼跨事件行为/情绪规律并清理待审队列 |
| `/review-errors` | `review-errors.md` | `/review-errors` | 启动 3 分钟错题合成句清仓，针对高危语法卡与复现池做快译+挖空打分 |
| `/practice` | `practice.md` | `/practice`（或 Linter 求救/范文后自动触发） | 诊断本次写作暴露问题、预判未来易卡壳词汇、并给出范文 4 步内化练习法 |
| `/push-check` | `git-sync.md` | `/push-check` 或“帮我推了吧” | 扫描全仓（含 Obsidian 手工改动），按主题细粒度拟定 Commit 摘要；用户确认后执行提交并推送 |
