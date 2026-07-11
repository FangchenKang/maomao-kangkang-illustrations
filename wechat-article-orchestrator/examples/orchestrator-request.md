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
workflow_mode=auto
delivery_mode=copy_page
```

正文配图默认全部使用 Q版，并保持毛毛、康康角色风格统一。只有我明确提出不要 Q版时，才可以使用 normal。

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
