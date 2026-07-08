---
name: ian-xiaohei-illustrations
description: 生成毛毛 / 康康双角色个人 IP 的中文正文配图、高信息密度观点解释图、教学海报型配图和结构化论证图。用于中文文章、帖子、博客、Notion 文档、方法论、统计推断、回归、研究设计、政策工具、机制分析、理论框架、流程、结构、状态、隐喻或观点的清新动漫风配图、文章插图、shot list、角色选择、character=maomao、character=kangkang、character=couple、character=maomao_kangkang、character=auto、character_render_mode=normal|chibi|mixed、去标题/改图等任务；默认使用 character=auto，在毛毛、康康、情侣同框之间按内容自动选择。
---

# 毛毛 / 康康双角色个人 IP 正文配图

## 核心定位

为中文文章设计和生成 16:9 横版正文配图。目标不是商业海报、PPT 信息图、人物设定图、课堂讲解图或普通场景插画，而是先找到正文里最需要被看懂的结构关系、矛盾、机制路径或概念隐喻，再选择毛毛、康康或二人情侣同框作为“视觉行动者”，把这个关系画成一张清新、干净、轻学术、有正文解释力的动漫手绘配图。

正文配图永远先服务观点和概念，不先展示角色。每张图必须先把文本中的结构关系转译为具体物件或空间隐喻，例如路径、桥、秤、漏斗、拼图、线团、地图、抽屉、夹层、档案盒、门、网格、河流、台阶、透镜或转换装置。角色只能通过动作参与这个隐喻，例如拉开缠绕的线、把碎片拼成框架、推开堵住的门、在迷宫中标注路径、把混乱卡片归类、用小工具连接断裂的桥、把抽象变量放进漏斗或秤盘。角色不能只是站在白板旁边指示内容，也不能成为画面中心人物。

观点优先是硬约束，不是可选风格。每张图必须围绕一句明确的 `thesis_statement` 组织；这句话不是标题装饰，而是整张图的中心判断。如果一张图没有明确观点，只是在展示概念、列举模块或做可爱插画，判定为不合格。正文配图的目标不是“告诉读者这里有几个概念”，而是“帮助读者迅速理解作者的核心判断”。概念结构、角色动作、解释装置、支撑模块、结论输出都必须服务于这句观点。

同时支持“高信息密度解释图模式”：当内容涉及研究方法、统计推断、政策工具、机制分析、制度逻辑、理论框架、研究设计等复杂主题时，可以生成观点表达型解释图、教学海报型配图或结构化论证图。此模式以“主观点 + 主解释装置 + 3-5 个支点模块 + 单人或双人协作”为基本布局，允许出现标题横幅、主观点句、概念模块、箭头、简短说明、判断框、风险框、流程框和结论框。它不是普通 PPT，也不是角色海报，而是清新动漫正文插图与教学结构图的混合形态。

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
- `references/composition-patterns.md`：概念优先、观点装置型、高信息密度和角色协作构图模式。
- `references/prompt-template.md`：单张生图提示词模板，包含观点型高信息密度字段。
- `references/qa-checklist.md`：生成后检查和迭代规则，包含观点表达和信息密度检查。
- `assets/characters/`：角色参考图，安装 skill 时会随 skill 一起复制。
- `assets/examples/`：旧示例仅作 legacy 参考，不进入默认生成路径。

## 工作流

默认顺序固定为：1. 先读正文；2. 提炼一句核心观点 `thesis_statement`；3. 拆出 3-5 个 `supporting_points`；4. 为这句观点选择主解释装置；5. 再决定角色模式 `maomao` / `kangkang` / `couple` / `auto`；6. 安排角色执行推动、拆解、连接、校准、递送、归类或判断动作；7. 最后检查图中是否形成“观点—支点—装置—结论”的完整链条。人物、配色、可爱风格、Q 版形象都只能服务观点表达，不能反过来主导图像。

### 1. 消化正文

先读用户给的正文、链接、Notion 页面、Markdown 文件或截图内容，不急着选人物。提炼：

- 核心观点是什么
- 哪些段落承担认知转折
- 哪些内容适合用图解释
- 哪些地方只适合文字，不需要图
- 是否指定了 `character=...`

不要平均配图。优先选择“认知锚点”，例如核心判断、输入输出闭环、分流、前后对比、结构张力、共同成长、研究路径、方法分层、常见误区。

### 2. 提炼观点与概念关系

先提炼这张图要表达的一句话；如果无法写出合格的 `thesis_statement`，不得进入角色选择或生图：

- `thesis_statement`：必填主导字段。这张图要直接讲清楚的核心观点句，必须是一句完整判断，而不是主题词；优先使用“不是……而是……”“不应只……而应……”“关键不在于……而在于……”等判断结构。它必须出现在画面显著位置。
- `supporting_points`：必填，默认 3-5 个。支撑主观点的关键支点，例如证据、风险、步骤、判断、结果或提醒，不能随便堆概念。

再回答概念结构问题：

- `text_anchor`：这张图对应正文中的哪一句或哪一段。
- `core_problem`：这段话最难理解的核心问题是什么。
- `concept_structure`：背后的结构关系是什么，例如因果链、张力、转换、分层、循环、吸纳、过滤、压缩、连接、断裂或校准。
- `visual_metaphor`：用什么具体物件或空间隐喻表达这个结构。
- `explanatory_objects`：哪些物件真正承担解释功能，例如路径、桥、秤、漏斗、拼图、齿轮、线团、地图、抽屉、夹层、档案盒、门、网格、河流、台阶。
- `main_explanatory_device`：主解释装置是什么，例如天平、机器、工作台、分析框架、流程总控台、分层框架、研究工坊。
- `module_blocks`：围绕主装置布置的模块，如风险、证据、步骤、判断、结果、提醒。
- `decision_or_output_block`：必填或强烈建议。用一个结论区、判断区、输出卡、综合判断区或结果盒明确这张图最终得出什么。
- `information_density`：`low` / `medium` / `high`。研究方法、统计推断、理论框架、政策机制、研究设计类默认至少 `medium`，优先 `high`。
- `text_budget`：控制图中允许多少简短中文文字；高信息密度模式可以有主观点句和 3-5 个模块，但每个模块仍要短。
- `viewpoint_priority`：固定为 `true`。先表达观点，再分解结构。
- `weak_output_guard`：如果图像只是在列概念、不表达判断、没有结论区，禁止输出，先重写 shot list。

### 3. 解析角色

在概念关系和视觉隐喻确定后，再解析用户显式参数：

- `character=maomao`：只使用毛毛。
- `character=kangkang`：只使用康康。
- `character=couple` 或 `character=maomao_kangkang`：毛毛和康康情侣同框。
- `character=auto`：根据内容自动选择，默认模式。
- `character_render_mode=normal`：正常动漫比例，默认模式。
- `character_render_mode=chibi`：Q 版或轻 Q 版，适合双人协作、轻教学、方法入门、公众号配图。
- `character_render_mode=mixed`：主图正常比例，小模块或角落使用 Q 版。

如果用户没有指定，按 `references/character-routing.md` 选择。每张图都要从 `characters/characters.json` 注入对应角色的外貌、服装、签名元素、配色、适用场景和禁止项。禁止默认回到旧小黑、黑色实心怪物或旧红橙蓝批注体系。

角色的功能是推动、拆解、连接、校准、标注或整理视觉隐喻。默认 `character_weight` 不超过画面视觉重量的 20%-30%，不能压过概念结构。

主题复杂、信息模块多、需要共同整理或共同判断时，可以主动选择 `couple` + `character_render_mode=chibi` 或 `mixed`。毛毛负责采集、整理、递送、标注、连接经验细节；康康负责校准、分析、分层、判断、搭建框架。即便是 Q 版，也不能变成纯可爱贴纸图。

### 4. 先出配图策略

如果用户只是说“分析怎么配图 / 思考哪些地方需要配图”，先给 shot list。每张图写清楚：

- 放在哪个段落后
- `text_anchor`
- 图的主题
- 核心意思
- `thesis_statement`
- `supporting_points`
- `core_problem`
- `concept_structure`
- `visual_metaphor`
- `main_explanatory_device`
- `module_blocks`
- `decision_or_output_block`
- `information_density`
- `text_budget`
- 结构类型
- `character_mode`
- `character_render_mode`
- `selected_character`
- `palette_source`
- `relationship_mode`
- `cooperation_design`：双人模式下二人分别承担什么解释动作
- `character_function`：角色在图里做什么动作帮助读者理解结构
- `character_weight`：默认不超过 20%-30%
- `explanatory_objects`
- `forbidden_layout`
- 建议元素
- 建议中文标注词

默认 4-8 张。文章很短时 1-3 张；长文也不要轻易超过 9 张。够用就好，避免把正文做成画册。

### 5. 单张生成

如果用户明确要求“生成 / 输出 / 做图 / 帮我生成”，不要停下来等确认；用内置 `image_gen` 每张单独生成。不要把多张图拼在一张里。

每张图只讲一个核心结构。提示词必须包含：

- 16:9 横版中文正文配图
- `viewpoint_priority=true`：先表达观点，再分解结构；没有明确观点句不得作图
- `teaching_poster_mode=true|false`
- `thesis_statement` 和 `supporting_points`
- `main_explanatory_device`、`module_blocks`、`decision_or_output_block`、`information_density`、`text_budget`
- `text_anchor`、`core_problem`、`concept_structure`、`visual_metaphor`
- `character={maomao|kangkang|couple|maomao_kangkang|auto}` 和 `character_render_mode={normal|chibi|mixed}` 的解析结果
- 所选角色的外貌、默认服装、签名元素、配色和禁忌
- 清新、干净、动漫手绘、轻学术、适合正文配图
- 符合 `text_budget` 的短中文标注；高信息密度模式允许主观点句和 3-5 个模块
- 大量留白
- 视觉中心是主观点、主解释装置、模块关系或问题结构
- 角色必须用动作参与结构，不能只是站桩、讲课或摆拍
- 禁止空洞站桩、只剩可爱角色、信息太少、无明确观点句、只有概念标签没有判断、只有结构没有结论、普通讲课照、人物居中摆拍、霓虹赛博、暗黑风、旧小黑风格

情侣同框时必须表现温柔、自然、克制、共同成长；二人必须共同完成一个解释动作，例如毛毛递送证据、整理细节或连接经验，康康校准、分层或综合判断。不要偶像剧化、不要过度亲密、不要夸张恋爱漫画。

### 6. 概念优先检查

生成前后都做两个移除测试：

- 如果去掉角色，图像是否仍然能表达核心概念；如果不能，说明概念结构太弱，需要重画。
- 如果去掉物件结构，只剩人物，图像是否会失去正文解释力；如果没有失去，说明人物喧宾夺主，需要重画。
- 如果是高信息密度模式，读者是否能在 3 秒内看到主观点，且能顺着主装置读到 3-5 个支点；如果不能，说明观点层级不清。
- 如果删掉顶部观点句和模块标签，画面是否仍有基本结构；如果只剩角色，是否立刻失去解释力；如果只剩装置，是否还能读出核心逻辑。
- 检查是否形成“观点—支点—装置—结论”的完整链条；如果只有输入和过程、没有结果模块或判断方向，说明观点表达不够强，需要重画。
- 高信息密度观点图默认至少包含 1 个 `thesis_statement`、1 个主装置、3-5 个 `supporting_points`、1 个结论/输出模块、1 组角色解释动作；缺少其中两项以上，视为信息不足，不建议输出。不要把“配图简洁”误解为“信息贫乏”。

### 7. 检查与迭代

生成后检查 `references/qa-checklist.md`。如果出现以下问题，优先重生成或局部编辑：

- 角色选错
- 没有明确视觉隐喻或解释物件
- 没有明确主观点句，或只有概念标签没有判断
- 没有结论区、判断区、输出区或综合判断模块
- 角色只是站在白板、桌子或画面中央
- 人物面积过大，压过概念结构
- 角色服装或发型不符合 `characters/characters.json`
- couple 被当成第三个独立人物
- 情侣同框没有共同完成解释动作，或过度甜腻、姿势太戏剧化
- 配色没有来自所选角色
- 画面回到旧小黑、黑色实心怪物或旧红橙蓝批注体系
- 画面太满、太像 PPT、中文太多或错字严重

### 8. 保存交付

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
