---
name: ian-xiaohei-illustrations
description: 生成毛毛 / 康康双角色个人 IP 的中文正文配图。用于中文文章、帖子、博客、Notion 文档、工作流文档、方法论、流程、结构、状态、隐喻或观点的清新动漫风正文配图、文章插图、配图建议、shot list、角色选择、character=maomao、character=kangkang、character=couple、character=maomao_kangkang、character=auto、去标题/改图等任务；默认使用 character=auto，在毛毛、康康、情侣同框之间按内容自动选择。
---

# 毛毛 / 康康双角色个人 IP 正文配图

## 核心定位

为中文文章设计和生成 16:9 横版正文配图。目标不是商业海报、PPT 信息图或普通动漫头像，而是先理解文章里的关键判断、流程、结构、状态或隐喻，再选择毛毛、康康或二人情侣同框，把它画成一张清新、干净、轻学术、有正文解释力的动漫手绘配图。

默认角色不再是旧小黑形象。默认使用 `character=auto`：

- 毛毛：适合自然、生活、阅读、田野、治愈、柔和表达、轻学术、文艺观察。
- 康康：适合知识解释、方法论、课堂、学术汇报、公共议题、研究工作流、理性表达。
- 毛毛 & 康康情侣同框：适合陪伴、共同成长、情侣互动、共同学习、一起调研、一起阅读、一起记录生活。

## 先读这些参考

按任务需要读取，不要一次塞满上下文：

- `characters/characters.json`：统一角色入口，包含 `maomao`、`kangkang`、`couple` 三个配置节点；`couple` 是关系和同框模式，不是第三个独立人物。
- `references/character-routing.md`：`character=maomao|kangkang|couple|maomao_kangkang|auto` 的选择规则。
- `references/characters.md`：毛毛、康康、情侣同框的可读版角色说明和旧目录名兼容说明。
- `references/style-dna.md`：角色驱动配色、画风、文字和禁忌。
- `references/composition-patterns.md`：单人角色和情侣同框的构图模式。
- `references/prompt-template.md`：单张生图提示词模板。
- `references/qa-checklist.md`：生成后检查和迭代规则。
- `assets/characters/`：角色参考图，安装 skill 时会随 skill 一起复制。
- `assets/examples/`：旧示例仅作 legacy 参考，不进入默认生成路径。

## 工作流

### 1. 消化正文

先读用户给的正文、链接、Notion 页面、Markdown 文件或截图内容。提炼：

- 核心观点是什么
- 哪些段落承担认知转折
- 哪些内容适合用图解释
- 哪些地方只适合文字，不需要图
- 是否指定了 `character=...`

不要平均配图。优先选择“认知锚点”，例如核心判断、输入输出闭环、分流、前后对比、角色状态变化、共同成长、研究路径、方法分层、常见误区。

### 2. 解析角色

先解析用户显式参数：

- `character=maomao`：只使用毛毛。
- `character=kangkang`：只使用康康。
- `character=couple` 或 `character=maomao_kangkang`：毛毛和康康情侣同框。
- `character=auto`：根据内容自动选择，默认模式。

如果用户没有指定，按 `references/character-routing.md` 选择。每张图都要从 `characters/characters.json` 注入对应角色的外貌、服装、签名元素、配色、适用场景和禁止项。禁止默认回到旧小黑、黑色实心怪物或旧红橙蓝批注体系。

### 3. 先出配图策略

如果用户只是说“分析怎么配图 / 思考哪些地方需要配图”，先给 shot list。每张图写清楚：

- 放在哪个段落后
- 图的主题
- 核心意思
- 结构类型
- `character_mode`
- `selected_character`
- `palette_source`
- `relationship_mode`
- 角色在图里承担什么表达动作
- 建议元素
- 建议中文标注词

默认 4-8 张。文章很短时 1-3 张；长文也不要轻易超过 9 张。够用就好，避免把正文做成画册。

### 4. 单张生成

如果用户明确要求“生成 / 输出 / 做图 / 帮我生成”，不要停下来等确认；用内置 `image_gen` 每张单独生成。不要把多张图拼在一张里。

每张图只讲一个核心结构。提示词必须包含：

- 16:9 横版中文正文配图
- `character={maomao|kangkang|couple|maomao_kangkang|auto}` 的解析结果
- 所选角色的外貌、默认服装、签名元素、配色和禁忌
- 清新、干净、动漫手绘、轻学术、适合正文配图
- 少量短中文标注
- 大量留白
- 角色必须参与核心表达动作
- 禁止 PPT、商业海报、复杂架构、霓虹赛博、暗黑风、旧小黑风格

情侣同框时必须表现温柔、自然、克制、共同成长；不要偶像剧化、不要过度亲密、不要夸张恋爱漫画。

### 5. 检查与迭代

生成后检查 `references/qa-checklist.md`。如果出现以下问题，优先重生成或局部编辑：

- 角色选错
- 角色服装或发型不符合 `characters/characters.json`
- couple 被当成第三个独立人物
- 情侣同框过度甜腻或姿势太戏剧化
- 配色没有来自所选角色
- 画面回到旧小黑、黑色实心怪物或旧红橙蓝批注体系
- 画面太满、太像 PPT、中文太多或错字严重

### 6. 保存交付

如果用户在 workspace 内工作，把最终图复制到：

```text
assets/<article-slug>-illustrations/
```

按顺序命名：

```text
01-topic-name.png
02-topic-name.png
```

角色参考图保存在：

```text
assets/characters/kangkang.png
assets/characters/maomao.png
assets/characters/maomao_kangkang_couple.png
```

保留原始生成文件，不要覆盖已有资产，除非用户明确要求替换。

## 输出口径

生成前的策略输出要短而准。生成后的交付要包含：

- 生成了几张
- 每张图的用途
- 每张图的 `character_mode` 和 `selected_character`
- 保存路径
- 哪些图最稳，哪些图是可选

目录名 `ian-xiaohei-illustrations/` 暂时保留为 legacy 安装路径；这不代表默认角色仍是小黑。默认视觉和 prompt 已切换为毛毛 / 康康双角色个人 IP。
