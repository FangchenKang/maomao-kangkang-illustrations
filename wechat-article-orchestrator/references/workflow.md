# 总控工作流与状态机

## 依赖状态

在写任何最终文件前检查两个依赖：

```text
layout_skill: available | unavailable
illustration_skill: available | unavailable
image_tool: available | unavailable
```

- 排版不可用：停止完整工作流，不拼装临时 HTML。
- 排版可用、配图不可用：完成全部文字文件，生成参数完整的占位计划。
- 配图或单张图片失败：保留文字文件和已经成功的图片，失败图最多重试一次。

## 状态顺序

```text
received
  -> layout_complete
  -> render_mode_locked
  -> illustration_plan_complete
  -> illustration_generation_complete_or_fallback
  -> assembly_complete
  -> copy_page_complete
  -> qa_complete
```

状态只能向前推进。后续阶段失败不能回滚或删除前序产物。

## 第一阶段：原文保护

1. 原样保存为 `original.txt`。
2. 记录字符数、SHA-256、接收时间和是否包含敏感信息。
3. 敏感事实、未公开数据、多人身份信息触发 `workflow_mode=plan_first`。
4. 不将文章发送给排版和配图以外的服务。
5. manifest 不保存密钥、Cookie、账户、手机号或私人路径。

## 第二阶段：排版交接

传给 `$wechat-editorial-layout` 的内容包括原文和文字参数。接收：

- `editing-report.md`
- `layout.md`
- `layout.html`
- 文字保真结论

文字保真至少记录原文字符数、整理后正文字符数、删除或增加的内容，以及编辑新增标题和引语。

## 第三阶段：全局 Q 版锁定

配图计划之前写入 `article-manifest.json`：

```json
{
  "global_character_render_mode": "chibi",
  "render_mode_source": "default_policy",
  "render_mode_reason": "公众号正文配图默认采用统一Q版风格",
  "allow_per_image_override": false
}
```

若用户明确要求 normal，`render_mode_source=explicit_user_request`，并在 `render_mode_reason` 保存用户要求的简短原文。不得仅凭“学术”或“正式”切换 normal。

## 第四阶段：配图计划

先确定整篇文章是否真的需要图片，再决定数量。`image_count=auto` 一般遵循：

- 1000 字以内：0-2 张
- 1000-2500 字：2-4 张
- 2500 字以上：3-6 张

字数只是上限参考，不按固定间隔插图。每个锚点必须能够回答“删除这张图会损失什么理解”。

## 第五阶段：生成与回退

逐图显式调用：

```text
Use $maomao-kangkang-illustrations with
character=<selected_character>
character_render_mode=<global_character_render_mode>
output_mode=<selected_output_mode>
```

失败处理：

1. 第一次失败：根据 QA 重写提示，明确重复 `character_render_mode=chibi`。
2. 第二次失败：`generation_status=placeholder`，保留插入位置和完整提示。
3. 继续完成 `final-article.md`、`final-wechat.html`、`copy-wechat.html`。

## 第六阶段：合并

`assemble_article.py` 只读取已经存在的布局和计划，不修改原文或重新决定锚点。插图必须匹配 `insertion_after_heading`，无法定位时直接报错，不能悄悄放到文章末尾。

## 第七阶段：复制页

`build_copy_page.py` 从最终 HTML 提取 `data-wechat-article=true` 的文章节点，放入 `article-body`。按钮、提示和调试信息必须位于 `article-body` 外部。

## 第八阶段：验收

`validate_outputs.py` 写出 `qa-report.md`。失败项必须带文件和原因。配图失败可以是带说明的降级交付，但文字缺失、渲染模式未锁定、复制范围错误属于阻断错误。

## 工作流模式

- `auto`：无敏感风险时自动运行到 QA。
- `plan_first`：先停在 `illustration_plan_complete`，等待确认。

用户明确要求审阅时不得把 `plan_first` 偷换成 `auto`。
