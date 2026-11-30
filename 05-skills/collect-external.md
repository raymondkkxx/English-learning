# Skill: 外部信息高信噪比收集 SOP (`collect-external`)

适用场景：用户丢入网页 URL、技术文章、PDF、Word、代码仓库或长段外部摘录，要求收集入库。

## 执行步骤

1. **提取与留痕（严防失真）**
   - 尽量获取完整正文与元数据（`title`、`author`、`url`、发布日期）。
   - 若部分内容无法抓取或为付费/截断内容，**显式说明缺失部分**，严禁脑补填充。
2. **去水提炼 + 逐字引用**
   - 套用模板 `03-resources/templates/tpl-source-external.md`。
   - 严格区分**原作者立场/结论**与**Agent 关联解读**。
   - 在 `## 3. 原文关键片段` 中保留关键论据或数据的**逐字引用（Blockquote `>`）**，确保后续回溯不依赖外部链接永久有效。
3. **查重与关联**
   - 读取 `_context/wiki-index.md` 与 `06-wiki/sources/`、`06-wiki/concepts/` 目录，检查是否已收录同源资料或相关概念。
   - 推荐 **2~5 条**高相关双链；若发现与用户已有原则/认知冲突，显式在 `## 4. Agent 关联与冲突检查` 中标出。
4. **落盘与待审登记**
   - 将草稿写入 `00-inbox/_staging/YYYY-MM-DD-slug.md`（`status: inbox`，`reviewed_by_user: false`）。
   - 在 `_context/inbox-queue.md` 追加一条待审记录。
   - 向用户汇报：**3 行核心摘要 + 建议最终归档路径（通常为 `06-wiki/sources/`）+ 建议关联的 Wiki 概念**，等待用户确认后再正式迁入 `06-wiki/`。
