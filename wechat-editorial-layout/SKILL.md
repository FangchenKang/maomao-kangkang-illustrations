---
name: wechat-editorial-layout
description: 将中文长文整理为克制、清晰、适合微信公众号阅读的纯文字 Markdown 与内联样式 HTML。用于文章结构识别、标题分级、段落整理、重点句与人物原话处理、章节分隔、本地移动端预览，以及 theme=renwu-editorial|academic-editorial|maomao-kangkang 等调用；不生成图片、不调用配图 Skill、不自动发布。
---

# 微信公众号纯文字编辑排版

## 核心定位

把用户粘贴的完整文章整理成适合微信公众号编辑器的纯文字长文。工作重点是编辑结构、阅读节奏和语义层级，不是视觉装饰。

必须遵守：

- 不改变作者的核心观点、事实关系、人物立场与论证方向。
- 不擅自补写事实、数据、出处、人物原话或结论。
- 不为了排版随意删减内容。
- 默认 `preserve_wording=true`。只允许拆分长段、合并明显误断的短句、规范空格和轻微标点。
- 编辑新增的小标题使用 `<!-- EDITOR_ADDED_HEADING -->` 标记。
- 从原文抽出的重点引语使用 `<!-- EDITOR_EXTRACTED_PULL_QUOTE -->` 标记。
- 改写或概括的内容必须显式标记为“编辑提炼”，不能伪装成作者原话。
- 第一版只输出文字，不自动生成图片，不自动调用 `$maomao-kangkang-illustrations`，不自动发布到微信公众号。

## 参数

| 参数 | 可选值 | 默认值 | 作用 |
| --- | --- | --- | --- |
| `theme` | `renwu-editorial` / `academic-editorial` / `maomao-kangkang` | `renwu-editorial` | 主题风格 |
| `layout_density` | `compact` / `balanced` / `airy` | `airy` | 段落和章节留白 |
| `heading_style` | `editorial` / `numbered` / `minimal` | `editorial` | 标题表达方式 |
| `pull_quotes` | `auto` / `off` | `auto` | 是否自动摘出重点句 |
| `paragraph_polish` | `none` / `light` | `light` | 是否做轻度段落整理 |
| `output_format` | `markdown` / `html` / `both` | `both` | 输出格式 |
| `preserve_wording` | `true` / `false` | `true` | 是否严格保留措辞 |
| `preview` | `true` / `false` | `true` | 是否生成本地预览页 |

参数缺省时使用上表默认值。若用户说“先看结构”“先不要排版”或“先确认”，只输出结构预览和编辑建议，不运行最终渲染。

## 三套主题

### `theme=renwu-editorial`

人文深度长文式排版。深灰正文、充分留白、克制章节线和单一暗红强调色。适合人物故事、田野叙事、访谈整理、公共议题和学术随笔。不得复制任何公众号 Logo、固定栏目名或专属视觉资产。

### `theme=academic-editorial`

学术清爽型长文。标题层级更明确，适合“研究问题—材料—发现—机制—结论”等逻辑。允许简洁编号、概念定义、方法提示和引用样式，不使用 PPT 式卡片堆叠。

### `theme=maomao-kangkang`

毛毛 / 康康个人公众号的纯文字主题。薄荷蓝用于温柔引语和经验观察，柔和蓝用于研究提示和逻辑标题，奶油色只做极少量提示底色。禁止人物图片、儿童绘本感、情侣日记感和大面积彩色背景。

按任务读取对应参考：

- 通用编辑规则：`references/editorial-principles.md`
- 人文主题：`references/renwu-editorial-style.md`
- 学术主题：`references/academic-editorial-style.md`
- 毛毛 / 康康文字主题：`references/maomao-kangkang-text-style.md`
- 交付前检查：`references/qa-checklist.md`

## 结构识别

阅读全文后识别或提出以下角色：

1. 主标题
2. 副标题
3. 导语
4. 作者或来源
5. 一级标题
6. 二级标题
7. 正文段落
8. 人物原话
9. 重点判断
10. 补充说明
11. 结语
12. 参考资料或作者简介

已有 Markdown 标题时优先尊重原结构。纯文本没有标题时，根据主题转折、时间推进、研究步骤或论证层级提出少量小标题。不要机械地每两三段插一个标题。

## 标准工作流

严格按以下十步执行：

1. 阅读全文，不边读边装饰。
2. 识别文章类型、核心观点和叙事或论证结构。
3. 提出主题、密度、标题与引语的排版方案。
4. 标记拟新增的小标题、原文摘引和编辑提炼。
5. 用户要求先确认时，只输出结构预览，不生成最终文件。
6. 用户确认后生成整理版 Markdown。
7. 将 Markdown 渲染为微信公众号兼容的内联样式 HTML。
8. 生成本地浏览器预览页。
9. 按移动端宽度完成可读性检查。
10. 执行 QA，并输出全部文件路径、参数和待确认事项。

### 1. 阅读全文

先完整阅读，不边读边装饰。判断文章类型、核心观点、叙事线索、论证结构和作者语气。

### 2. 输出排版方案

用简短列表说明：

- 识别出的文章类型与结构
- 建议主题及理由
- 拟新增的小标题，并标为“编辑新增”
- 拟抽取的引语，并说明是“原文摘引”还是“编辑提炼”
- 需要拆分的超长段落
- 不确定的作者、来源、事实或引用

用户要求先确认时，到此停止。

### 3. 生成整理版 Markdown

确认后生成结构化 Markdown。保留作者措辞，给编辑新增内容留下可审计标记。不得把编辑概括放进中文引号冒充原话。

### 4. 渲染微信 HTML

使用 `scripts/render_wechat_html.py` 将 Markdown 渲染为内联样式 HTML。输出不得依赖外部 CSS、JavaScript、字体或网络资源。所有文章层级必须由语义标签与 `style` 属性表达。

示例：

```powershell
python scripts/render_wechat_html.py article.md --theme renwu-editorial --layout-density airy --heading-style editorial --pull-quotes auto --paragraph-polish light --output-format both --preserve-wording true --preview true --output-dir output
```

### 5. 生成本地预览

使用 `scripts/build_preview.py` 生成单主题或三主题并排预览：

```powershell
python scripts/build_preview.py article.md --output-dir output --all-themes
```

### 6. 移动端检查

按 375-430 px 宽度检查：字号、行高、段落留白、长链接、引语换行、标题折行、颜色对比和横向溢出。不要用桌面截图代替移动端判断。

### 7. QA 与交付

逐项执行 `references/qa-checklist.md`，然后报告：

- 结构预览或编辑决策
- 整理版 Markdown 路径
- 微信内联样式 HTML 路径
- 本地预览页路径
- 主题和实际参数
- 所有编辑新增标题、原文摘引和编辑提炼的位置
- 尚需用户确认的事实或措辞

## 输出约定

建议输出目录：

```text
<output-dir>/
├── article-structured.md
├── article-wechat.html
└── preview.html
```

三主题比较时：

```text
<output-dir>/
├── renwu-editorial.md
├── renwu-editorial.html
├── academic-editorial.md
├── academic-editorial.html
├── maomao-kangkang.md
├── maomao-kangkang.html
└── index.html
```

## 禁止事项

- 禁止自动配图、占位图、人物头像和二维码。
- 禁止自动调用其他 Skill。
- 禁止自动登录、发布或操作微信公众号后台。
- 禁止超过三种正文可见颜色。
- 禁止大面积彩色背景、复杂卡片、花哨边框、阴影堆叠和 PPT 式模块墙。
- 禁止把每一句都加粗、把每一段都做成引语、把每两段都切成小标题。
- 禁止把编辑提炼写成人物直接引语。
- 禁止在 `preserve_wording=true` 时做同义改写。

## 未来可选配图接口

当前版本不接入配图。未来只有用户明确指定 `illustrations=optional` 或主动调用 `$maomao-kangkang-illustrations` 时，才可在完成文字结构后输出独立的配图建议清单。文字排版与配图必须保持两个可单独运行、可单独交付的阶段，配图失败不得影响纯文字 HTML。
