---
name: wechat-article-orchestrator
description: 微信公众号文章总控工作流。接收完整中文文章，协调 $wechat-editorial-layout 完成结构整理与微信 HTML，协调 $maomao-kangkang-illustrations 规划和生成统一 Q 版毛毛、康康、大吉导师或组合场景配图，再完成图文合并、QA、本地预览与富文本复制页。默认 theme=academic-editorial、character_render_mode=chibi；不保存公众号密钥，不自动发布。
---

# 毛毛 / 康康公众号文章总控

## 定位

本 Skill 是编排层，不重复实现排版或配图能力。它通过文件交接依次协调：

1. `$wechat-editorial-layout`：文章结构、段落、标题、重点引语、Markdown、内联样式 HTML 和文字预览。
2. `$maomao-kangkang-illustrations`：毛毛、康康、情侣协作、大吉导师或导师—学生配图，支持 `detailed`、`comic`、`analogy_comic`，以及 `normal`、`chibi` 渲染模式。

总控层负责原文保护、依赖检查、全局 Q 版策略、配图锚点、文件命名、失败回退、图文合并、复制页和最终 QA。不得修改两个子 Skill 的核心规则。

第一版不保存 `AppID`、`AppSecret`，不登录微信公众号，不调用发布接口，不把文件上传到互联网。

## 依赖检查

运行前检查以下 Skill 是否可调用，并在 `article-manifest.json` 记录状态：

- `$wechat-editorial-layout`
- `$maomao-kangkang-illustrations`

依赖矩阵：

| 排版 Skill | 配图 Skill | 行为 |
| --- | --- | --- |
| 可用 | 可用 | 执行完整排版、配图、合并、复制页工作流 |
| 可用 | 不可用 | 保留完整文字交付，在插图位置生成包含明确参数的占位符和可执行配图计划 |
| 不可用 | 可用 | 停止完整工作流，说明缺少排版依赖；不得临时拼凑低质量 HTML |
| 不可用 | 不可用 | 停止并报告两个依赖均不可用 |

任何配图失败都不得删除或覆盖已经完成的 `layout.md`、`layout.html` 和 `editing-report.md`。

## 参数与默认值

### 文字排版

| 参数 | 可选值 | 默认值 |
| --- | --- | --- |
| `theme` | `renwu-editorial` / `academic-editorial` / `maomao-kangkang` | `academic-editorial` |
| `layout_density` | `compact` / `balanced` / `airy` | `airy` |
| `heading_style` | `editorial` / `numbered` / `minimal` | `editorial` |
| `paragraph_polish` | `none` / `light` | `light` |
| `preserve_wording` | `true` / `false` | `true` |
| `output_format` | `markdown` / `html` / `both` | `both` |
| `preview` | `true` / `false` | `true` |

### 配图

| 参数 | 可选值 | 默认值 |
| --- | --- | --- |
| `illustrations` | `off` / `auto` / `required` | `auto` |
| `image_count` | `auto` / `1` / `2` / `3` / `4` / `5` / `6` | `auto` |
| `character` | `maomao` / `kangkang` / `couple` / `daji` / `mentor_with_kangkang` / `auto` | `auto` |
| `character_render_mode` | `normal` / `chibi` / `auto` | `chibi` |
| `output_mode` | `detailed` / `comic` / `analogy_comic` / `auto` | `auto` |
| `text_density` | `low` / `low_to_medium` / `high` / `auto` | `auto` |

`auto` 的硬默认是少文字、强动作、强情节。除非用户显式要求高信息密度、教学海报、结构化解释、概念结构图、观点图、知识卡片、信息图或图上较多解释，否则不得把 `text_density` 解析为 `high`，也不得因为文章学术、正式或复杂而自动选择文字密集的 `detailed`。

封面默认：`text_density=low`、`dialogue_preferred=false`、`cover_text_budget=minimal`，最多主标题加一句副标/点题短句。正文漫画默认：`text_density=low_to_medium`、`dialogue_preferred=true`、`panel_count=4`；需要有效铺垫和角色消化时使用六格。

### 工作流与交付

| 参数 | 可选值 | 默认值 |
| --- | --- | --- |
| `workflow_mode` | `auto` / `plan_first` | `auto` |
| `delivery_mode` | `copy_page` / `files_only` | `copy_page` |

## Q 版强默认

`character_render_mode=chibi` 是总控层硬默认，不是普通建议：

1. 用户未指定时，`global_character_render_mode=chibi`。
2. 用户指定 `character_render_mode=auto` 时，仍解析为 `chibi`。
3. `detailed`、`comic`、`analogy_comic` 全部继承同一个全局 Q 版模式。
4. “正式、学术、严肃”不能触发 `normal`；`detailed + chibi` 必须保留完整知识结构。
5. 只有用户明确写 `character_render_mode=normal`，或明确说“不要 Q 版”“非 Q 版”“正常动漫比例”时，才使用 `normal`。
6. 同一篇文章不得自动混用 `normal` 与 `chibi`。
7. 单图覆盖只有在用户明确提出该图例外时允许，并记录原始要求。
8. Q 版只让表达更亲和，不得削弱观点、模块、动作、对白、误判、纠正或结论。

默认 manifest 必须记录：

```json
{
  "global_character_render_mode": "chibi",
  "render_mode_source": "default_policy",
  "render_mode_reason": "公众号正文配图默认采用统一Q版风格",
  "allow_per_image_override": false
}
```

## 工作流模式

- `workflow_mode=auto`：文章接收后自动完成排版、配图计划、Q 版生成或占位回退、合并、复制页和 QA。
- `workflow_mode=plan_first`：先交付结构方案与 `illustration-plan.json`，用户确认后才生成图片和最终合并文件。

用户只说“把这篇文章做成公众号”时，解析为 `workflow_mode=auto + character_render_mode=chibi`。

文章包含未公开数据、敏感事实、多人身份信息，或用户明确要求审阅时，改用 `plan_first`。

## 八阶段执行顺序

### 1. 接收并保护原文

1. 将原文保存为 `original.txt`。
2. 计算保存后完整原文的字符数和 SHA-256。
3. 不改变事实、数据、案例和核心观点。
4. 区分作者原文、编辑新增标题、编辑摘引与编辑提炼。
5. 不写入任何密钥、账户或私人认证信息。
6. 只把文章交给两个明确依赖，不发送给无关服务。

### 2. 调用排版 Skill

显式调用 `$wechat-editorial-layout`，传入：

```text
theme=<theme>
layout_density=<layout_density>
heading_style=<heading_style>
paragraph_polish=<paragraph_polish>
preserve_wording=<preserve_wording>
output_format=both
preview=<preview>
```

保存：

- `editing-report.md`
- `layout.md`
- `layout.html`

必须记录排版前后正文字符与文字保真结论。

总控内部默认向排版层请求 `both`，因为图文合并和复制页需要 Markdown 与 HTML 两种中间件。`output_format` 控制最终交付偏好；当 `delivery_mode=copy_page` 与 `output_format=markdown` 冲突时，解析为 `both` 并在 manifest 记录原因。

### 3. 确定全局人物渲染模式

在选锚点之前解析 `global_character_render_mode`。记录：

- `global_character_render_mode`
- `render_mode_source`
- `render_mode_reason`
- `allow_per_image_override`

总控层与配图子 Skill 都以 chibi 为默认。每次调用配图 Skill 仍必须显式传入解析结果，避免版本差异或调用省略造成风格漂移。

### 4. 规划认知锚点

读取 `layout.md`，只选择删除后会降低理解力的段落：

1. 核心观点
2. 难理解的机制
3. 反差、误区或悖论
4. 可生活化类比的抽象概念
5. 阶段性总结
6. 有完整情节的段落

每个锚点先做“情节化可表达性”判断：能否用角色动作、人物对话、单场景隐喻、四格或六格讲清。如果可以，不得先给出高信息密度详细图。模式优先级为：单场景动作隐喻 -> 四格漫画 -> 六格漫画 -> `detailed`；封面保持单场景，不自动分格。

禁止按固定间隔配图。每个任务必须写入 `illustration-plan.json`：

- `image_id`
- `asset_type`
- `insertion_after_heading`
- `text_anchor`
- `source_excerpt`
- `illustration_goal`
- `thesis_statement`
- `selected_character`
- `global_character_render_mode`
- `image_character_render_mode`
- `selected_output_mode`
- `explicit_high_density_request`
- `mode_selection_reason`
- `low_text_strategy_reason`
- `text_density`
- `caption_budget`
- `dialogue_preferred`
- `panel_count`
- `cover_text_budget`
- `aspect_ratio`
- `caption`
- `reason_for_inclusion`
- `explicit_user_render_override`
- `skill_invocation`

如果删除某张图不会影响理解，就从计划中删除。

### 5. 路由模式和角色

`output_mode=auto`：

- 封面、正文配图、漫画感、生活化类比、轻松、Q 版、分镜、对话感、易懂或少文字 -> 优先单场景动作隐喻、`comic` 或 `analogy_comic`
- 误区、统计概念、真假判断、适合生活类比的定义 -> 默认 `analogy_comic`
- 人物互动、田野故事、导师反馈、轻叙事转折 -> 默认 `comic`
- 只有用户明确要求讲清多层机制/结构、知识图、观点图、教学海报、海报式图解或高信息密度 -> `detailed`

理论、机制、研究方法、政策工具或研究发现只是内容信号，不是自动高密度信号。总控必须记录用户是否显式要求高信息密度，以及每张图为何选择该模式；用户未显式要求时，记录“采用少文字情节化策略”的具体理由。

`character=auto`：

- 自然、田野、生活观察、人文叙事 -> `maomao`
- 统计、方法论、理论分析、公共议题 -> `kangkang`
- 共同学习、共同调研、协作解释、双重认知分工 -> `couple`
- 导师讲话、学术指导、论文修改、成长建议、研究方法训练、课堂讲解、答辩准备 -> `daji`
- 大吉明确指导康康、康康记录或修改论文 -> `mentor_with_kangkang`

方法论主题需要细分：学生或研究者自主拆解问题时用 `kangkang`；导师讲解、批注、评价和引导时用 `daji`。`mentor_with_kangkang` 是导师—学生组合，不得误写成 couple。

渲染模式不参与自由路由：默认、`auto`、`detailed`、`comic`、`analogy_comic` 均为 `chibi`，仅显式 normal 请求例外。

### 6. 调用配图 Skill

每张图必须单独调用 `$maomao-kangkang-illustrations`，显式写入：

```text
character=<selected_character>
character_render_mode=<global_character_render_mode>
output_mode=<selected_output_mode>
text_density=<text_density>
panel_count=<panel_count>
explicit_high_density_request=<true|false>
```

全局不是 normal 时，禁止省略 `character_render_mode=chibi`。图片保存到 `images/`，命名为 `01-short-name.png`、`02-short-name.png`。

每张图最多自动重试一次。第二次仍失败时：

- 不阻断文字交付。
- 在对应位置保留参数完整的占位符。
- 在 `image-manifest.md` 和 `qa-report.md` 记录失败原因。

### 7. 图文合并

运行：

```powershell
python wechat-article-orchestrator/scripts/assemble_article.py \
  --layout-md <output>/layout.md \
  --layout-html <output>/layout.html \
  --plan <output>/illustration-plan.json \
  --output-dir <output>
```

脚本必须按标题锚点插入图片或占位符，生成：

- `final-article.md`
- `final-wechat.html`
- `image-manifest.md`

图片统一使用 `width:100%`、`height:auto`、不超过 6 px 圆角、统一上下间距与图注样式。

### 8. 复制页、预览与 QA

当 `delivery_mode=copy_page` 时生成复制页：

```powershell
python wechat-article-orchestrator/scripts/build_copy_page.py \
  --final-html <output>/final-wechat.html \
  --output <output>/copy-wechat.html
```

校验：

```powershell
python wechat-article-orchestrator/scripts/validate_outputs.py <output>
```

当 `preview=true` 时启动本地 HTTP 预览：

```powershell
python wechat-article-orchestrator/scripts/serve_preview.py <output>
```

默认打开 `http://127.0.0.1:8765/copy-wechat.html`，文件不会上传互联网。

## 输出目录

所有生成结果写入：

```text
output/<date>-<article-slug>/
├── original.txt
├── editing-report.md
├── layout.md
├── layout.html
├── illustration-plan.json
├── images/
├── image-manifest.md
├── final-article.md
├── final-wechat.html
├── copy-wechat.html
├── article-manifest.json
└── qa-report.md
```

`output/` 必须被 Git 忽略。`examples/` 只允许虚构、公开、可复现内容。

`delivery_mode=files_only` 时不要求 `copy-wechat.html`；其他核心文件仍按清单生成。`illustrations=off` 时保留空的 `images/` 与明确的 `image-manifest.md`，不插入占位符。

## 交付规则

- `illustrations=off`：不规划或生成图片，直接交付文字版和复制页。
- `illustrations=auto`：只为高价值认知锚点配图，图片失败时使用占位符。
- `illustrations=required`：图片失败时自动重试一次；仍失败则明确报告，但文字文件继续交付。
- `delivery_mode=files_only`：不生成复制页，但仍生成最终 Markdown、HTML、manifest 和 QA。
- `delivery_mode=copy_page`：生成 `copy-wechat.html`，供浏览器复制富文本。

最终报告必须列出：依赖状态、文字保真、全局渲染模式、逐图角色与模式、图片生成状态、失败回退、文件路径、复制说明和发布前人工检查项。

## 禁止事项

- 禁止修改两个依赖 Skill 的核心规则来迁就总控层。
- 禁止把 normal 作为普通 auto 结果。
- 禁止未经用户允许混用 normal 与 chibi。
- 禁止 Q 版导致详细图信息减少、漫画情节缺失或角色身份漂移。
- 禁止用户未显式要求高信息密度时自动堆叠标签、说明板、碎小文字或密集概念框。
- 禁止把普通封面做成海报说明书；封面最多主标题加一句副标/点题短句。
- 禁止漫画只有摆拍和对白堆砌而没有问题、行动、纠正和点题。
- 禁止图片失败后删除文字排版结果。
- 禁止把 HTML 源码直接当公众号正文交付。
- 禁止保存密钥或自动发布公众号。
- 禁止将本地图片可自动进入公众号素材库作为承诺。

## 继续阅读

- `references/workflow.md`：阶段、状态机和失败隔离。
- `references/illustration-routing.md`：锚点、角色、模式与 Q 版强默认。
- `references/insertion-rules.md`：Markdown / HTML 插图与占位符规范。
- `references/wechat-copy-guide.md`：手动复制和发布步骤。
- `references/qa-checklist.md`：20 项最终验收。
- `templates/article-manifest.json`：文章级状态模板。
- `templates/illustration-plan.json`：逐图计划模板。
- `templates/copy-page.html`：富文本复制页模板。
