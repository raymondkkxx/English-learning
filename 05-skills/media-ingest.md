# Skill: 统一图片附件与事件笔记归档剧本 (`media-ingest`)

适用场景：用户采用**“起点 A”**（在对话中直接发送图片/照片，说明在做什么练习或发生了什么事），需要将原图无损统一归档、并借助 Markdown + YAML + Obsidian Bases 实现表格化筛选与摘要级全文检索。

---

## 核心原则

1. **原图零改动、扁平统一存放**：所有图片直接平铺放入 `03-resources/attachments/`，**不按目录归类**，也不修改原图像素或嵌入元数据。
2. **一件事 / 一次练习一篇笔记**：不按单张图片拆碎文件；同一次练习的多张图片统一嵌入同一篇事件/练习笔记中。
3. **摘要级全文检索**：不强求逐字全文 OCR，而是把题源/场景、手写批注原话、关键动作和图片关键词写入笔记正文与 YAML `keywords`，兼顾检索命中率与信噪比。

---

## 执行步骤（起点 A 自动化链路）

1. **命名并归档原图**：
   - 将对话上传的图片按 `YYYY-MM-DD-<主题简写>-<序号>.<ext>` 语义化重命名，直接存入 `03-resources/attachments/`。
2. **创建/更新事件或练习笔记**（套用 `03-resources/templates/tpl-media-event.md`）：
   - 存放位置：属于某专项则放入 `01-projects/<项目名>/`；无明确项目归属则放入 `00-inbox/daily/` 或待审区。
   - **YAML 必填**：`type: practice-log`、`created`、`project`、`action`、`feeling`、`keywords`（提取图中可搜关键词列表）、`attachments`（图片双链列表）、`tags`（含 `#mod/photo`）、`related`（项目内专题笔记或日常记录双链）。
   - **正文结构**：
     - 当次现场与体感变化；
     - 图片摘要与手写批注（全文检索层）；
     - 若图中有明确给 Agent 的指令标注（如 `Agent 生词本`），顺手整理高价值词组/线索；
     - 用 `![[文件名.jpg]]` 嵌入原图。
3. **自动汇入全库筛选总表**：
   - `03-resources/图片与练习总表.base` 会自动收录所有 `type == "practice-log"` 或带 `keywords` 的笔记，无需手动维护表格。
4. **日流水同步与记忆回执**：
   - 在 `00-inbox/daily/YYYY-MM-DD.md` 留下一条关联记录（含体感原话），并在回复末尾输出 Memory Receipt。
