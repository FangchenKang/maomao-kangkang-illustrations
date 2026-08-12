# 调用示例

## 默认 Q 版一键工作流

Use $wechat-article-orchestrator，
把下面这篇文章制作成可复制到微信公众号的完整图文文章。

要求：

```text
theme=academic-editorial
illustrations=auto
image_count=4
character=auto
output_mode=auto
text_density=auto
workflow_mode=auto
delivery_mode=copy_page
```

正文配图默认全部使用 Q版，并保持毛毛、康康、大吉及组合模式的角色风格统一。只有我明确提出不要 Q版时，才可以使用 normal。

我没有要求高信息密度，因此配图默认少文字、强动作、强情节：优先单场景动作隐喻、四格或六格漫画，不要自动做成密集知识海报。每张计划图请记录模式选择理由和少文字策略。

请自动完成文章结构整理、微信公众号排版、配图锚点规划、Q版图片生成、图文合并和富文本复制页。

```text
<粘贴完整文章>
```

## 显式 normal 例外

Use $wechat-article-orchestrator，
处理下面这篇文章。本次明确使用 `character_render_mode=normal`，不使用 Q版。

```text
<粘贴完整文章>
```

只有这种明确要求才允许总控把全局人物渲染模式设为 `normal`；“正式”“学术”或“严肃”等词本身不会触发切换。

## 导师文章自动路由大吉

Use $wechat-article-orchestrator，
把下面这篇关于导师指导论文写作、研究设计和修改训练的文章制作成公众号图文。

```text
theme=academic-editorial
illustrations=auto
character=auto
character_render_mode=chibi
output_mode=auto
```

配图规划应优先路由到 `daji`；出现“大吉指导康康修改论文”的明确段落时，可使用 `mentor_with_kangkang`。导师—学生场景不得误画为情侣。

除非文章请求明确写“论文结构图”或“方法教学海报”，导师场景应优先用论文批注、学生提问、自然对话、修改箭头和一张下一步卡片，避免多模块文字墙。

```text
<粘贴完整文章>
```
