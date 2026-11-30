# Skill: 观察任务布置、追踪与收网 SOP (`observation-tracker`)

适用场景：某些隐性规律（如情绪触发点、社交分寸、特定手感、审美偏好）单靠一两次回忆难以看清，需要 Agent 布置观察任务，在生活中连续采样后再提炼。

## 1. 创建观察任务
1. 与用户对齐观察目标、关注信号和**最低摩擦的记录方式**（一句话、拍张照、30 秒语音）。
2. 套用 `03-resources/templates/tpl-observation-task.md`，在 `02-areas/observations/`（长期）或 `01-projects/`（短期）创建任务主卡（建议用户确认后落盘）。
3. 同步更新 `_context/active-observations.md` 看板（`status: observing`）。

## 2. 过程追踪与样本挂载
1. 日常对话中读取 `_context/active-observations.md`，一旦发现匹配的新经历/照片/碎碎念，提醒用户是否挂载为该任务的新样本。
2. 每次挂载样本：
   - 原始样本按 `field-note` 存入 `00-inbox/daily/` 或 `06-wiki/sources/`；
   - 在观察任务主卡 `## 3. 已收集样本列表` 追加双链，并更新 `current_samples`；
   - 同步刷新 `_context/active-observations.md` 中的样本进度。
3. 若样本长期无进展且接近 `due_check`，适度给出微调记录方式的建议（降低记录成本）。

## 3. 收网提炼（Synthesis）
1. 当 `current_samples >= min_samples`（或覆盖正反案例），将看板状态标为 `ready-to-synthesize` 并提示用户。
2. 对比所有关联样本，提炼出**共性规律、触发条件、反例边界**：
   - 生成 `tacit-principle` 或 `analysis` 草稿；
   - 必须附上所有支撑样本的双链；
   - 经用户确认后正式写入 `06-wiki/`，并将观察任务主卡迁入 `04-archives/`（状态改为 `archived`）或保留在 `02-areas/` 更新为 `completed`。
