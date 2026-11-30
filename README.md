# English-learning 英语学习个人知识库

一个兼容 **Obsidian + Git + AI Agent** 的双轨英语学习个人知识库：既用来沉淀**高信噪比的英语语料、听力/阅读/写作/词汇方法论**，也用来捕捉和提炼**个人在英语学习中的真实卡点、口腔肌肉记忆、应试与输出直觉**。

## 目录导航

- `00-inbox/`：原始缓冲区
  - `daily/`：按天记录的“诚实摄影师”现场日志与碎片倾诉
  - `_staging/`：Agent 抓取的外部草稿、待审转写与变更提案（`_staging/media/` 放待审音视频/图）
- `01-projects/`：有明确截止时间的短期专项
- `02-areas/`：长期关注的英语领域（含 `listening/`、`speaking/`、`reading-writing/`、`vocab-chunks/`、`observations/`、`decision-principles/`）
- `03-resources/`：静态资源
  - `attachments/YYYY-MM/`：正式归档的图片/音频/视频（大文件默认由 `.gitignore` 排除，Markdown 保留文字转录与相对链接）
  - `templates/`：6 类标准化笔记模板
  - `corpora/` & `references/`：大型语料与参考手册
- `04-archives/`：已结项项目与过期归档
- `05-skills/`：Agent 执行收集、隐性挖掘、观察追踪与周期复盘的剧本及快捷指令
- `06-wiki/`：经本人审定后的常青知识库
  - `sources/`：外部原文存档与已审定的原始现场/转写
  - `entities/`：人物、工具、书籍、项目档案
  - `concepts/`：原子化概念、踩坑记录、个人决策原则与模式
  - `analyses/`：深度调研报告与周/月度自我规律复盘
- `_context/`：Agent 热记忆索引（个人档案摘要、活跃观察任务看板、Wiki 导航、待审队列）
- `AGENTS.md` / `CLAUDE.md`：Agent 行为准则与工作流总纲（`.agents/skills/` 为 Antigravity 自动发现的技能入口）

## 常用交互方式（详见 `05-skills/commands/capture-commands.md`）

在对话中你可以直接对 Agent 说自然语言，或使用快捷指令：
- **丢链接 / 文档**：`/capture <URL或文件>` — 自动去水提炼 + 保留原文片段进 `_staging/` 待审
- **现场流水记录**：`/photo` — 进入“诚实摄影师”模式，帮你记录画面与心理活动，不急着拔高总结
- **语音 / 图视频挖掘**：`/voice` 或直接发图/视频+一句话感受 — 获取口述/拍摄建议并完成归档转录
- **细节深挖**：`/interview` — 让 Agent 通过 1~3 轮具体提问把模糊直觉挖出来
- **观察任务**：`/observe <主题>` — 布置长期观察任务，设定关注信号与样本数，成熟后再收网
- **复盘与召回**：`/review`（周期规律提炼）或 `/recall <问题>`（翻出历史踩坑与个人原则）
- **版本追溯与推送**：`/push-check` — 扫描全仓变动（含 Obsidian 手工改动），按主题拟定细粒度 Commit 摘要并在确认后推送
