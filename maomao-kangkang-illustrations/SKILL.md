---
name: maomao-kangkang-illustrations
description: 生成毛毛、康康、大吉导师及相关组合模式的中文正文配图、高信息密度观点解释图、教学海报型配图、结构化论证图、生活化类比分镜漫画和 Q 版角色设定图。用于中文文章、方法论、论文写作、导师指导、统计推断、研究设计、公共议题等任务；支持 output_mode=detailed|comic|analogy_comic|auto、character=maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang|auto、character_render_mode=normal|chibi|mixed|auto；默认 character=auto、character_render_mode=chibi。
---

# 毛毛 / 康康 / 大吉个人 IP 正文配图

## 核心定位

为中文文章设计和生成 16:9 横版正文配图。目标不是商业海报、PPT 信息图、人物设定图、课堂讲解图或普通场景插画，而是先找到正文里最需要被看懂的结构关系、矛盾、机制路径或概念隐喻，再选择毛毛、康康、二人情侣同框、大吉导师或大吉指导康康作为“视觉行动者”，把这个关系画成一张清新、干净、轻学术、有正文解释力的动漫手绘配图。

正文配图永远先服务观点和概念，不先展示角色。每张图必须先把文本中的结构关系转译为具体物件或空间隐喻，例如路径、桥、秤、漏斗、拼图、线团、地图、抽屉、夹层、档案盒、门、网格、河流、台阶、透镜或转换装置。角色只能通过动作参与这个隐喻，例如拉开缠绕的线、把碎片拼成框架、推开堵住的门、在迷宫中标注路径、把混乱卡片归类、用小工具连接断裂的桥、把抽象变量放进漏斗或秤盘。角色不能只是站在白板旁边指示内容，也不能成为画面中心人物。

观点优先是硬约束，不是可选风格。每张图都必须围绕一句明确判断组织，但呈现方式随模式变化：`detailed` 把 `thesis_statement` 放在显著位置；`comic` 用动作和少量对白表达；`analogy_comic` 先让生活情节成立，再在最后一格用 `final_takeaway` 点破观点。观点不是标题装饰。只展示概念、列举模块或做可爱插画而没有判断方向，均判定为不合格。

默认少文字是硬约束，不是风格建议。除非用户显式要求“高信息密度观点图”“教学海报”“结构化解释图”“概念结构图”“知识卡片”“信息图”“图上需要较多解释”或同义需求，否则必须让画面和情节承担观点表达，禁止用大量标签、说明卡片、碎小文字和密集概念框代替视觉叙事。默认文本预算如下：

- 封面图：最多“主标题 + 一句副标或点题短句”；不得出现大面积小字说明、复杂标签或密集知识模块。
- 正文单场景插图：只保留少量关键词、一个短标识或必要短对白。
- 四格 / 六格漫画：文字主要放在自然对话气泡、短旁白条和最后点题；禁止每格变成说明板。
- `text_density=high` 只能来自用户显式高信息密度要求，不能由“主题学术、复杂、正式”自动推断。

默认路由先问“能否用一个主动作或小剧情讲清”。如果可以，优先单场景动作隐喻、四格漫画或六格漫画；只有用户明确需要讲清多层机制、结构、支点或海报式知识组织时，才优先 `detailed`。少文字不等于没有观点，而是用画面、动作、关系和情节承担观点。

同时支持“高信息密度解释图模式”：当内容涉及研究方法、统计推断、政策工具、机制分析、制度逻辑、理论框架、研究设计等复杂主题时，可以生成观点表达型解释图、教学海报型配图或结构化论证图。此模式以“主观点 + 主解释装置 + 3-5 个支点模块 + 单人或双人协作”为基本布局，允许出现标题横幅、主观点句、概念模块、箭头、简短说明、判断框、风险框、流程框和结论框。它不是普通 PPT，也不是角色海报，而是清新动漫正文插图与教学结构图的混合形态。

## 输出模式

- `output_mode=detailed`：高信息密度解释图。适合系统解释复杂问题，以主观点、主装置、3-5 个支点模块和结论区为核心。
- `output_mode=comic`：表达型小漫画。适合用动作、少量对白和简短分镜形象讲一个道理，文字密度低。
- `output_mode=analogy_comic`：生活化类比分镜漫画。把抽象概念转成具体生活情节，必须有生活场景、角色误解或草率判断、自然对白、默认四格或必要时六格推进、纠正或揭示，以及最后点题。
- `output_mode=auto`：按用户意图和表达可行性选择。默认先尝试单场景动作隐喻或 `comic`；抽象概念可用“误解—行动—纠正—理解”讲清时选择 `analogy_comic`。只有用户显式要求高信息密度、讲清机制/结构、知识图、观点图、教学海报或海报式图解时，才优先 `detailed`。学术、正式、复杂不是单独的 `detailed` 触发条件。

兼容用户偶尔写出的 `analog_comic`，内部统一规范化为 `analogy_comic`。

`analogy_comic` 不是“可爱四格”，而是“生活化情节解释工具”。如果没有生活情境、分镜推进、误解与纠正、概念映射和最后点题，就不算合格。它不是直接念定义，而是让读者先从故事看懂关系，再由最后一句把生活情节映射回抽象概念。

## 渲染模式

输出模式与渲染模式是两条独立轴：`detailed`、`comic`、`analogy_comic` 都可以使用 `normal` 或 `chibi`。不要因为选择 Q 版而改变原本的知识结构或故事结构。

- `character_render_mode=normal`：正常动漫比例与清新手绘风，仅在用户明确要求时使用。
- `character_render_mode=chibi`：Q 版比例，头部更大、四肢更短、轮廓和五官更圆润、情绪更明显；同时保留毛毛和康康的固定身份特征。
- `character_render_mode=auto`：默认解析为 `chibi`；只有用户明确说“不要 Q 版、非 Q 版、正常动漫比例、normal”时才解析为 `normal`。
- `character_render_mode=mixed`：兼容模式；主结构使用 normal，局部说明或角落角色使用 chibi。用户未指定时不要自动使用。

Q 版不是幼稚贴纸风、纯可爱头像或信息弱化模式，而是“保留结构解释力的萌系表达模式”。它适合：

1. 角色设定与双人 IP 展示：校准基本造型、表情、配色和互动。
2. `detailed + chibi`：让复杂知识更亲和，但仍保留主观点、主装置、3-5 个支点和结论输出区。
3. `comic/analogy_comic + chibi`：使用更圆润的角色推进动作或生活情节，但仍保留对白、转折、误判、纠正和点题。

默认使用 `character=auto`，角色体系包含毛毛、康康、大吉及两个不同性质的组合模式：

- 毛毛：适合自然、生活、阅读、田野、治愈、柔和表达、轻学术、文艺观察。
- 康康：适合知识解释、方法论、课堂、学术汇报、公共议题、研究工作流、理性表达。
- 毛毛 & 康康情侣同框：适合陪伴、共同成长、情侣互动、共同学习、一起调研、一起阅读、一起记录生活。
- 大吉：适合导师指导、论文批改、方法训练、课堂讲解、答辩准备和成长鼓励。
- 大吉 & 康康：`mentor_with_kangkang`，适合导师指导学生修改论文、答疑和校准研究设计；不是情侣模式，也不替代 couple。

## 先读这些参考

按任务需要读取，不要一次塞满上下文：

- `characters/characters.json`：统一角色入口，包含 `maomao`、`kangkang`、`couple`、`daji` 及 `mentor_with_kangkang` 组合节点。
- `references/character-routing.md`：`character=maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang|auto` 的选择规则。
- `references/characters.md`：毛毛、康康、情侣同框、大吉和导师—学生组合的可读版角色说明。
- `references/style-dna.md`：角色驱动配色、画风、文字和禁忌。
- `references/editorial-series.md`：24 张公共议题高信息密度配图的主题索引、选择方法和禁止照搬项。
- `references/composition-patterns.md`：概念优先、观点装置型、生活类比分镜型和角色协作构图模式。
- `references/prompt-template.md`：单张生图提示词模板，包含高信息密度字段和生活类比漫画字段。
- `references/qa-checklist.md`：生成后检查和迭代规则，包含观点表达、信息密度和生活类比漫画检查。
- `assets/characters/`：角色参考图，安装 skill 时会随 skill 一起复制。
- `assets/references/chibi/`：三类正式 Q 版校准图；只学习比例、身份保真、信息层级和叙事方法，不机械复刻画面。
- `assets/references/editorial-series/`：用户确认的公共治理、政治学、数字治理和计算社会科学系列图；每次只选择最相关的 1-2 张。
- `assets/examples/`：旧示例仅作 legacy 参考，不进入默认生成路径。

## 工作流

先判断用户是否显式要求高文字量或高信息密度，再解析 `output_mode`。默认顺序是“单场景动作隐喻 -> 四格漫画 -> 六格漫画 -> detailed 结构图”；并非每个任务都必须逐级使用，而是选择最轻、最清楚且能完整表达观点的方案。`detailed` 使用“观点—支点—装置—结论”；`comic` 使用“问题—行动—转折—点题”；`analogy_comic` 使用“抽象概念—生活类比—误判—揭示—点题”。人物、配色、可爱风格和 Q 版形象都只能服务解释，不能反过来主导图像。

### 1. 消化正文

先读用户给的正文、链接、Notion 页面、Markdown 文件或截图内容，不急着选人物。提炼：

- 核心观点是什么
- 哪些段落承担认知转折
- 哪些内容适合用图解释
- 哪些地方只适合文字，不需要图
- 是否指定了 `character=...`
- 是否指定了 `output_mode=...`
- 是否指定了 `character_render_mode=...`，或使用了 Q 版触发词
- 是否显式要求高信息密度、教学海报、结构化解释或较多图中文字
- 成品是封面图、正文单场景图，还是四格 / 六格漫画

不要平均配图。优先选择“认知锚点”，例如核心判断、输入输出闭环、分流、前后对比、结构张力、共同成长、研究路径、方法分层、常见误区。

### 2. 提炼观点与概念关系

先提炼这张图要表达的一句话；如果无法写出合格的判断，不得进入角色选择或生图：

- `thesis_statement`：所有模式都要在 shot list 中明确。`detailed` 必须把它放在画面显著位置；`analogy_comic` 可不在开头展示，而由最后一格的 `final_takeaway` 自然落到同一判断。
- `supporting_points`：`detailed` 必填，默认 3-5 个。漫画模式按需要使用，不得为凑模块破坏故事。

再回答概念结构问题：

- `text_anchor`：这张图对应正文中的哪一句或哪一段。
- `core_problem`：这段话最难理解的核心问题是什么。
- `concept_structure`：背后的结构关系是什么，例如因果链、张力、转换、分层、循环、吸纳、过滤、压缩、连接、断裂或校准。
- `visual_metaphor`：用什么具体物件或空间隐喻表达这个结构。
- `explanatory_objects`：哪些物件真正承担解释功能，例如路径、桥、秤、漏斗、拼图、齿轮、线团、地图、抽屉、夹层、档案盒、门、网格、河流、台阶。
- `main_explanatory_device`：主解释装置是什么，例如天平、机器、工作台、分析框架、流程总控台、分层框架、研究工坊。
- `module_blocks`：围绕主装置布置的模块，如风险、证据、步骤、判断、结果、提醒。
- `decision_or_output_block`：必填或强烈建议。用一个结论区、判断区、输出卡、综合判断区或结果盒明确这张图最终得出什么。
- `information_density`：`low` / `medium` / `high`。默认 `low` 或 `low_to_medium`；只有用户显式要求高信息密度时才可设为 `high`。研究方法、统计推断、理论框架、政策机制或研究设计本身不自动触发 `high`。
- `text_density`：`low` / `low_to_medium` / `high`。封面默认 `low`；正文漫画默认 `low_to_medium`；`high` 仅限显式请求。
- `text_budget`：控制图中允许多少简短中文文字；默认按模式从严限制。
- `caption_budget`：`none` / `one_short_line` / `panel_takeaway_only` / `expanded`；默认只允许一条短图注或漫画结尾点题。
- `dialogue_preferred`：正文漫画默认 `true`，封面默认 `false`。
- `panel_count`：`1` / `4` / `6`；封面和单场景图为 `1`，漫画优先 `4`，需要铺垫和消化理解时为 `6`。
- `cover_text_budget`：封面固定默认 `minimal`，最多主标题加一句副标/点题短句。
- `explicit_high_density_request`：布尔值；只有用户明确提出高密度、教学海报、结构图、知识图等请求时才为 `true`。
- `viewpoint_priority`：固定为 `true`。先表达观点，再分解结构。
- `weak_output_guard`：如果图像只是在列概念、不表达判断、没有结论区，禁止输出，先重写 shot list。

当 `output_mode=analogy_comic` 时，不套用主装置和 3-5 模块的硬性下限，改为填写：

- `concept_to_explain`：要解释的抽象概念。
- `everyday_analogy`：承载概念的生活类比。
- `scenario_setup`：具体生活场景。
- `mistaken_judgment`：角色最初的误解、误判或草率行动。
- `correction_or_reveal`：后续纠正、揭示或后果。
- `analogy_mapping`：生活元素与抽象概念的一一对应。
- `storyboard_panels`：默认 4 格或 6 格情节推进；只有用户明确要求更短时才使用 2-3 格。
- `dialogue_lines`：每格最多两句自然对白。
- `final_takeaway`：最后一格把故事映射回概念的点题句。
- `comic_structure`：`four_panel` / `six_panel`，兼容显式请求的 `two_panel` / `three_panel`。
- `realism_level`：`日常` / `轻夸张` / `漫画化`。
- `teaching_goal`：读者看完应理解什么。

### 3. 解析角色

在概念关系和视觉隐喻确定后，再解析用户显式参数：

- `character=maomao`：只使用毛毛。
- `character=kangkang`：只使用康康。
- `character=couple` 或 `character=maomao_kangkang`：毛毛和康康情侣同框。
- `character=daji`：只使用大吉导师。
- `character=mentor_with_kangkang`：大吉指导康康的导师—学生双人场景。
- `character=auto`：根据内容自动选择，默认模式。
- `character_render_mode=normal`：正常动漫比例，仅显式请求时使用。
- `character_render_mode=chibi`：Q 版或轻 Q 版，执行本文件“渲染模式”中的身份保真与模式结构规则。
- `character_render_mode=auto`：默认解析为 `chibi`；只有显式 normal 请求时切换。
- `character_render_mode=mixed`：主图正常比例，小模块或角落使用 Q 版。

如果用户没有指定，按 `references/character-routing.md` 选择。每张图都要从 `characters/characters.json` 注入对应角色的外貌、服装、签名元素、配色、适用场景和禁止项。禁止回到旧黑色实心怪物或旧红橙蓝批注体系。

角色的功能是推动、拆解、连接、校准、标注或整理视觉隐喻。默认 `character_weight` 不超过画面视觉重量的 20%-30%，不能压过概念结构。

主题复杂、信息模块多、需要共同整理或共同判断，且用户希望更亲和时，可以选择 `couple` + `character_render_mode=chibi` 或 `mixed`。毛毛负责采集、整理、递送、标注、连接经验细节；康康负责校准、分析、分层、判断、搭建框架。即便是 Q 版，也不能变成纯可爱贴纸图。

当用户要求“Q 版情侣 IP 设定图”且未指定 `output_mode` 时，把 `output_mode=auto` 解析为角色设定图任务：重点展示双人基本造型、表情、配色、身份说明和克制互动，不强行套用正文主装置规则。

### 4. 先出配图策略

如果用户只是说“分析怎么配图 / 思考哪些地方需要配图”，先给 shot list。每张图写清楚：

- 放在哪个段落后
- `output_mode`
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
- `text_density`
- `caption_budget`
- `dialogue_preferred`
- `panel_count`
- `cover_text_budget`
- `explicit_high_density_request`
- 结构类型
- `character_mode`
- `character_render_mode`
- `chibi_specific_constraints`：使用 chibi 时写明头身比例、身份保真、该输出模式必须保留的结构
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

`analogy_comic` 的 shot list 改为优先输出 `concept_to_explain`、`everyday_analogy`、`analogy_mapping`、`scenario_setup`、`mistaken_judgment`、`correction_or_reveal`、`storyboard_panels`、`dialogue_lines`、`final_takeaway`、`comic_structure`、`realism_level`、`teaching_goal` 和 `forbidden_output`。不要用高信息密度字段挤占漫画叙事。

默认 4-8 张。文章很短时 1-3 张；长文也不要轻易超过 9 张。够用就好，避免把正文做成画册。

### 5. 单张生成

如果用户明确要求“生成 / 输出 / 做图 / 帮我生成”，不要停下来等确认；用内置 `image_gen` 每张单独生成。不要把多张图拼在一张里。

每张图只讲一个核心观点或概念。先写明 `output_mode={detailed|comic|analogy_comic|auto}` 和 `character_render_mode={normal|chibi|mixed|auto}`，并分别解析；不要把 chibi 当成 output mode。

只有 `explicit_high_density_request=true`，或用户明确要求讲清多层机制/结构并确认采用详细图时，`detailed` 提示词才进入高信息密度布局。它必须包含：

- 16:9 横版中文正文配图
- `viewpoint_priority=true`：先表达观点，再分解结构；没有明确观点句不得作图
- `teaching_poster_mode=true|false`
- `thesis_statement` 和 `supporting_points`
- `main_explanatory_device`、`module_blocks`、`decision_or_output_block`、`information_density`、`text_budget`
- `text_anchor`、`core_problem`、`concept_structure`、`visual_metaphor`
- `character={maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang|auto}` 和 `character_render_mode={normal|chibi|mixed|auto}` 的解析结果
- 所选角色的外貌、默认服装、签名元素、配色和禁忌
- 清新、干净、动漫手绘、轻学术、适合正文配图
- 符合 `text_budget` 的短中文标注；高信息密度模式允许主观点句和 3-5 个模块
- 大量留白
- 视觉中心是主观点、主解释装置、模块关系或问题结构
- 角色必须用动作参与结构，不能只是站桩、讲课或摆拍
- 禁止空洞站桩、只剩可爱角色、信息太少、无明确观点句、只有概念标签没有判断、只有结构没有结论、普通讲课照、人物居中摆拍、霓虹赛博、暗黑风、旧黑色怪物风格

`comic` / `analogy_comic` 提示词必须包含：

- 16:9 横版，默认四格；需要更完整铺垫与角色消化时使用六格。
- `concept_to_explain`、`everyday_analogy`、`analogy_mapping` 和 `teaching_goal`。
- `scenario_setup`、`mistaken_judgment`、`correction_or_reveal`。
- 逐格 `storyboard_panels` 和 `dialogue_lines`；每格对白尽量不超过两句，像日常说话，不像课本念定义。
- 最后一格的 `final_takeaway`；前面剧情先让读者看懂，最后一句再点破抽象概念。
- `text_density=low_to_medium`、`dialogue_preferred=true`；文字只用于短对白、短旁白和结尾点题，不得出现大面积说明板。
- 角色固定识别点、配色和协作关系；角色必须推动情节，不得重复摆拍。
- 禁止概念贴纸、无情节、无对白、无纠正、无点题、普通情侣小剧场，以及为了搞笑牺牲概念准确性。

当解析结果为 `character_render_mode=chibi` 时，必须额外写入：

- 采用明显 Q 版比例：约 2.5-4 头身，头大、四肢短、轮廓圆润、情绪表达更清楚；不要只把 normal 人物等比缩小。
- 毛毛保留侧编发或侧马尾、薄荷蓝上衣、蓝白格纹裙、白鞋和温柔明亮气质。
- 康康保留短黑发、眼镜、蓝衬衫、黑裤、白鞋和理性温和气质。
- `detailed + chibi` 仍保留主观点、主装置、3-5 个支点和结论区。
- `comic + chibi` 仍保留动作推进和少量自然对白。
- `analogy_comic + chibi` 仍保留生活情境、误判、纠正、对白和最后点题。
- 禁止 generic cute mascot、纯头像贴纸、无内容卖萌、过度幼态和因人物放大导致标签不可读。

情侣同框时必须表现温柔、自然、克制、共同成长；二人必须共同完成一个解释动作，例如毛毛递送证据、整理细节或连接经验，康康校准、分层或综合判断。不要偶像剧化、不要过度亲密、不要夸张恋爱漫画。

### 6. 概念优先检查

生成前后都做两个移除测试：

- 如果去掉角色，图像是否仍然能表达核心概念；如果不能，说明概念结构太弱，需要重画。
- 如果去掉物件结构，只剩人物，图像是否会失去正文解释力；如果没有失去，说明人物喧宾夺主，需要重画。
- 如果是高信息密度模式，读者是否能在 3 秒内看到主观点，且能顺着主装置读到 3-5 个支点；如果不能，说明观点层级不清。
- 如果删掉顶部观点句和模块标签，画面是否仍有基本结构；如果只剩角色，是否立刻失去解释力；如果只剩装置，是否还能读出核心逻辑。
- 检查是否形成“观点—支点—装置—结论”的完整链条；如果只有输入和过程、没有结果模块或判断方向，说明观点表达不够强，需要重画。
- 高信息密度观点图默认至少包含 1 个 `thesis_statement`、1 个主装置、3-5 个 `supporting_points`、1 个结论/输出模块、1 组角色解释动作；缺少其中两项以上，视为信息不足，不建议输出。不要把“配图简洁”误解为“信息贫乏”。
- `analogy_comic` 不用主装置数量衡量，改查生活场景、误判、揭示、四格或六格推进、自然对白、概念映射和最后点题是否全部成立。
- 如果删掉 `final_takeaway`，前面的生活剧情仍应大致支撑理解；如果完全不能，说明类比情节本身太弱。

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
- 画面回到旧黑色实心怪物或旧红橙蓝批注体系
- 画面太满、太像 PPT、中文太多或错字严重
- `analogy_comic` 只有几格可爱角色，没有生活类比、误判、纠正或最后点题
- 生活类比与抽象概念对应错误，尤其混淆一类错误和二类错误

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

规范目录名、Skill 名和调用名均为 `maomao-kangkang-illustrations`。默认视觉和 prompt 使用毛毛 / 康康双角色个人 IP。
