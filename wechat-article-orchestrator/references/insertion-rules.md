# 图文插入规则

## 锚点

每张图使用 `insertion_after_heading` 指向整理版 Markdown 中一个真实存在的一级或二级标题。不得使用“第 N 段”这种经过再次编辑就会漂移的位置。

无法找到标题时：

- 不插入文章末尾。
- 报告缺失锚点。
- 保留原始布局文件。
- 修正 plan 后重新合并。

## Markdown

成功图片：

```markdown
<!-- ILLUSTRATION image_id=img-01 render_mode=chibi -->
![图片说明](images/01-short-name.png)

*图片说明*
```

占位回退：

```markdown
<!-- ILLUSTRATION_PLACEHOLDER image_id=img-01 character=kangkang character_render_mode=chibi output_mode=detailed -->
> **配图占位 01**：图片说明。生成参数已保存在 illustration-plan.json。
```

占位符必须包含 image id、角色、render mode 和 output mode，方便后续补图。

## HTML

成功图片使用：

```html
<figure data-image-id="img-01" data-render-mode="chibi" style="margin:32px 0;">
  <img src="images/01-short-name.png" alt="图片说明" style="display:block;width:100%;max-width:100%;height:auto;margin:0;border-radius:6px;">
  <figcaption style="margin:10px 0 0;color:#6F7A80;font-size:13px;line-height:1.7;text-align:center;">图片说明</figcaption>
</figure>
```

占位符使用浅灰虚线边框，不模仿最终图片，不自动生成装饰图形。所有样式必须内联。

## 尺寸

- 默认横版 `16:9`。
- 宽度统一 `100%`。
- 高度 `auto`，禁止固定高度裁切。
- 圆角不超过 `6px`。
- 上下间距统一，不能因图片比例导致正文跳动。

## 图片说明

- 一句话，说明图帮助理解什么。
- 不重复标题，不写营销语。
- 不把占位或生成状态写进正式 caption。
- 失败状态只写入 placeholder 和 image manifest。

## 图片路径

图片只放在：

```text
output/<date>-<article-slug>/images/
```

命名：

```text
01-short-name.png
02-short-name.png
```

不得引用 `generated_images`、下载目录、临时路径或用户主目录。
