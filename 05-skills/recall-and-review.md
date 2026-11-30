# Skill: 场景触发召回与周期复盘 SOP (`recall-and-review`)

目标：彻底解决“收藏即吃灰”，让过往踩坑、个人原则和碎片现场在真正需要时被唤醒，并定期沉淀为自我认知。

## 1. 场景触发召回（Just-in-Time Recall）
1. **何时触发**：用户提出以下请求时自动执行——
   - 做重要决策或两难权衡；
   - 处理人际沟通、协作冲突或社交分寸拿捏；
   - 技术选型、架构设计或开启新项目；
   - 显式调用 `/recall`。
2. **检索路径**：
   - 第一跳：读取 `_context/user-profile.md`（优先检查 `#action/recall-priority`）与 `_context/wiki-index.md`。
   - 第二跳：按关键词或 `#tacit/pitfall` `#tacit/decision` 搜索 `06-wiki/concepts/` 与 `06-wiki/analyses/`。
3. **呈现方式**：
   - 仅召回**真正高相关**的 1~3 条历史经验，避免刷屏干扰。
   - 在回答开头用简短提示块呈现，必须带原笔记双链与适用边界（例如：*“提示：你在 `[[xxx]]` 中踩过类似坑，当时结论是……”*）。

## 2. 周期性模式提炼（Weekly / Monthly Review）
1. **输入范围**：读取指定周期内的 `00-inbox/daily/`、`00-inbox/_staging/`、`06-wiki/sources/` 以及 `_context/active-observations.md`。
2. **分析重点**：
   - **重复出现的隐性信号**：跨事件出现 2 次以上的情绪波动、犹豫点、厌烦源或顺手时刻；
   - **认知与行为落差**：言行/原则与实际现场选择不一致的地方（往往藏着未说出口的真实诉求）；
   - **待清理滞留项**：提醒用户处理超过 14 天未审核的 `_staging/` 草稿。
3. **产出与确认**：
   - 套用 `03-resources/templates/tpl-analysis.md` 生成复盘报告提案；
   - 列出**拟新设的观察任务**与**拟晋升 `evergreen` 的原则清单**；
   - 经用户逐条确认后，正式写入 `06-wiki/analyses/`、`06-wiki/concepts/`，并同步更新 `_context/wiki-index.md` 与 `_context/user-profile.md`。
