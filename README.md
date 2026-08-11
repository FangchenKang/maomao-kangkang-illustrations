# Maomao / Kangkang Illustrations

> 把中文文章里的判断、流程、状态和隐喻，变成毛毛、康康或二人情侣同框的清新动漫风正文配图。
>
> 16:9 横版 | 毛毛 / 康康双角色个人 IP | 清新动漫手绘 | 轻学术正文配图 | Codex Skill

---

## 这个仓库是什么

Maomao / Kangkang Illustrations 是一个 Codex Skill，用来指导 AI Agent 为中文文章、帖子、博客、Notion 文档和方法论内容生成正文配图。

它的目标不是通用插画 prompt，也不是 PPT 信息图模板，而是：先理解文章里的认知锚点，再根据内容选择毛毛、康康或二人情侣同框，把一个判断、流程、结构、状态或隐喻画成一张有记忆点的 16:9 正文配图。

当前安装目录仍保留为：

```text
maomao-kangkang-illustrations/
```

这是 legacy 安装路径，保留它是为了不破坏现有本地引用。默认角色、默认配色、默认 prompt 和 QA 已经切换为毛毛 / 康康体系。

---

## 角色设定

### 毛毛 Maomao

毛毛是女性个人 IP 角色，气质清新、温柔、聪慧、治愈、亲和。她适合自然、生活、阅读、田野、轻学术、柔和表达、日常观察和文艺感内容。

固定识别点：深棕色侧编发或侧马尾、浅薄荷蓝短袖上衣、蓝白格纹长裙、白色休闲鞋。常用元素包括手机、书本、笔记本、帆布袋、草帽、叶子、山野、草地、田野。

### 康康 Kangkang

康康是男性个人 IP 角色，气质理性、温和、认真、友善、沉稳、聪慧。适合知识解释、方法论、课堂、学术汇报、公共议题、研究工作流和理性表达内容。

固定识别点：短黑发、眼镜、蓝色衬衫、黑色长裤、白色鞋子。常用元素包括眼镜、笔记本、钢笔、书本、电脑、耳机、学术讲堂、课堂、研究资料。

### 毛毛 & 康康 Couple

毛毛和康康是一组情侣关系的个人 IP，不是两个彼此孤立的角色。`couple` 表示二人同框时的关系、互动、构图和联合配色，不是第三个独立角色。

情侣同框时应温柔、自然、克制、共同成长。适合一起阅读、一起做笔记、一起讨论、一起散步、一起调研、一起看风景、一起参加学术活动、一起记录生活。不要过度甜腻、不要偶像剧化、不要夸张亲密。

---

## 角色参考图

根目录参考图：

```text
assets/characters/kangkang.png
assets/characters/maomao.png
assets/characters/maomao_kangkang_couple.png
```

Skill 安装目录内也保留一份：

```text
maomao-kangkang-illustrations/assets/characters/kangkang.png
maomao-kangkang-illustrations/assets/characters/maomao.png
maomao-kangkang-illustrations/assets/characters/maomao_kangkang_couple.png
```

统一角色配置：

```text
characters/characters.json
maomao-kangkang-illustrations/characters/characters.json
```

已通过验收的 Q 版参考图位于 `assets/references/chibi/`：`chibi_couple_ip_sheet_final.png` 校准双角色 IP 身份，`chibi_high_density_hypothesis_testing_final.png` 是 Q 版能力旗舰样例，`chibi_type_ii_error_analogy_comic_final.png` 校准生活化类比漫画。它们用于学习结构方法、角色保真、Q 版比例和表达逻辑，不用于机械复制。

Skill 内新增 `maomao-kangkang-illustrations/assets/references/editorial-series/`，收录 24 张用户确认的公共治理、政治学、数字治理和计算社会科学编辑图。用途索引与选择边界见 `maomao-kangkang-illustrations/references/editorial-series.md`；每次只选择与当前正文最相关的 1-2 张。

---

## 四种调用方式

- `character=maomao`：只使用毛毛。
- `character=kangkang`：只使用康康。
- `character=couple` 或 `character=maomao_kangkang`：毛毛和康康情侣同框。
- `character=auto`：根据内容自动选择毛毛、康康或情侣同框；这是默认模式。

自动选择规则：

- 偏自然、生活、阅读、田野、治愈、柔和表达、轻学术、文艺观察时优先毛毛。
- 偏知识解释、方法论、课堂、学术汇报、公共议题、研究工作流、理性表达时优先康康。
- 偏陪伴、共同成长、情侣互动、共同学习、一起调研、一起阅读、一起记录生活时优先情侣同框。

---

## 它会产出什么

默认输出：

- 16:9 横版中文正文配图
- 一篇文章的 4-8 张 shot list
- 每张图的主题、核心意思、结构类型、`character_mode`、`selected_character`、`palette_source`、`relationship_mode` 和建议中文标注
- 最终 PNG 图片，保存到 workspace 的 `assets/<article-slug>-illustrations/`

默认不输出：

- PPTX / PDF / Keynote
- SVG / HTML / Canvas 可编辑图
- 商业海报或封面 KV
- 大段文字型信息图

---

## 视觉风格

默认风格是清新、干净、动漫手绘、轻学术、生活感强的正文配图。

- 毛毛配色：薄荷蓝、天空蓝、奶油色、深棕、暖肤色。
- 康康配色：柔和蓝、衬衫蓝、深灰黑、浅灰白、暖肤色。
- 情侣同框配色：融合毛毛与康康的联合配色。
- 一张图只表达一个核心动作、结构、状态或隐喻。
- 角色必须参与核心表达动作，不能只是装饰。
- 禁止高饱和霓虹、暗黑风、赛博风、复杂架构图、PPT 感。
- 旧黑色怪物主体和旧红橙蓝批注体系仅作为历史风格说明，不再作为默认生成风格。

---

## 安装

克隆仓库：

```bash
git clone https://github.com/FangchenKang/ian-xinxi-illustrations.git
cd ian-xinxi-illustrations
```

复制 skill 到 Codex skills 目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./maomao-kangkang-illustrations "${CODEX_HOME:-$HOME/.codex}/skills/"
```

安装后，在 Codex 里使用：

```text
Use $maomao-kangkang-illustrations with character=auto 为这篇中文文章设计并生成几张毛毛 / 康康双角色个人 IP 正文配图。
```

---

## 怎么用

### 毛毛单人图

```text
Use $maomao-kangkang-illustrations with character=maomao 为下面这篇自然生活类文章生成 3 张毛毛正文配图。
要求：清新自然、轻学术、柔和生活感。毛毛保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹长裙、白色休闲鞋。

<粘贴文章>
```

### 康康单人图

```text
Use $maomao-kangkang-illustrations with character=kangkang 为下面这份方法论内容生成 4 张康康正文配图。
要求：温和理性、干净学术、适合知识解释。康康保留短黑发、眼镜、蓝色衬衫、黑色长裤、白色鞋子。

<粘贴文章>
```

### 情侣同框图

```text
Use $maomao-kangkang-illustrations with character=couple 为下面这篇共同成长主题文章生成 3 张毛毛 & 康康情侣同框正文配图。
二人可以一起阅读、一起做笔记、一起讨论、一起调研。关系要温柔自然克制，不要过度甜腻。

<粘贴文章>
```

### Auto 模式

```text
Use $maomao-kangkang-illustrations with character=auto 先不要生图。
请分析下面这篇文章适合用毛毛、康康还是情侣同框，并输出 5 张左右的 shot list。
每张图写清楚：放在哪段后、主题、核心意思、结构类型、character_mode、selected_character、palette_source、relationship_mode、角色动作、建议中文标注词。

<粘贴文章>
```

更多示例见 [examples/prompts.md](examples/prompts.md)。

---

## 工作流程

1. 读取文章、Markdown、Notion 内容、截图或用户给的主题。
2. 提炼核心观点、认知转折、流程结构和适合视觉化的段落。
3. 解析 `character=...`；没有指定时使用 `character=auto`。
4. 从 `characters/characters.json` 读取角色、服装、配色和禁忌。
5. 先输出 shot list：每张图只选一个认知锚点。
6. 为每张图选择结构类型：Workflow、系统局部、前后对比、角色状态、概念隐喻、方法分层、地图路线、小漫画分镜、单人观察或双人协作。
7. 每张图单独调用图像模型生成。
8. 按 QA checklist 检查：角色是否正确、服装是否一致、配色是否正确、情侣关系是否克制、是否误回旧风格。
9. 保存最终 PNG，并报告用途、角色模式和路径。

---

## 目录结构

```text
.
├── README.md
├── LICENSE
├── NOTICE.md
├── characters/
│   └── characters.json
├── assets/
│   ├── characters/
│   │   ├── kangkang.png
│   │   ├── maomao.png
│   │   └── maomao_kangkang_couple.png
│   └── ian-wechat-qr.jpg
├── examples/
│   ├── images/
│   └── prompts.md
└── maomao-kangkang-illustrations/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── characters/
    │   └── characters.json
    ├── assets/
    │   ├── characters/
    │   └── examples/
    └── references/
        ├── characters.md
        ├── character-routing.md
        ├── style-dna.md
        ├── composition-patterns.md
        ├── prompt-template.md
        └── qa-checklist.md
```

真正需要安装到 Codex 的仍是子目录：

```text
maomao-kangkang-illustrations/
```

---

## 注意事项

- 图片里的中文文字越短越稳定。
- 每张图只讲一个核心结构，不要把文章做成说明书。
- 角色必须承担表达动作；如果去掉角色画面仍然完全成立，说明角色太装饰。
- couple 是关系模式，不是第三个独立角色。
- 情侣同框要自然克制，不要过度甜腻。
- 如果中文错字严重，优先减少标注词并重生成。
- 后续可以安全改名 skill 目录，但需要同步更新 invocation、README、examples 和安装脚本。

---

## License

MIT License. See [LICENSE](LICENSE).
