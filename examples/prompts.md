# Prompt Examples

下面这些 prompt 可以直接复制到 Codex 里使用。当前 Skill 目录名和调用名统一为 `$maomao-kangkang-illustrations`，可使用毛毛、康康、大吉导师及对应组合模式。

新默认原则：正文配图先服务观点，再服务概念结构或故事关系，最后才安排角色。`detailed` 先写完整 `thesis_statement`，再找支点和装置；`analogy_comic` 先写内部观点与类比映射，再用生活情节推进并在最后一格点题。禁止普通站桩、白板讲课照、人物居中摆拍或只画好看的场景。

升级后的高信息密度模式：可以生成“观点表达型解释图 / 教学海报型配图 / 结构化论证图”，但只有用户显式指定时才优先使用。`thesis_statement` 是硬约束，不是可选标题；它必须是一句判断。请先写 `thesis_statement`，再拆 3-5 个 `supporting_points`，选择一个 `main_explanatory_device`，补上 `decision_or_output_block`。复杂、学术或正式不自动等于 `information_density=high`。

默认硬规则：除非用户明确要求高信息密度、教学海报、结构化解释或较多图中文字，否则优先少文字的单场景动作、四格或六格漫画。封面最多主标题加一句副标/点题短句；漫画文字只用于短对白、短旁白和最后点题。

## 默认少文字与情节化调用示例

### 示例 A：低文字封面

- 角色：`mentor_with_kangkang`
- render mode：`chibi`
- output mode：`comic`（单场景，不分格）
- 较多文字：不允许
- 期望结构：主标题 + 一句副标，达集批注论文，康康把批注变成下一步卡片
- 禁止：密集模块、小字说明、PPT 海报、白板站桩

```text
Use $maomao-kangkang-illustrations with character=mentor_with_kangkang and character_render_mode=chibi and output_mode=comic and text_density=low and panel_count=1，为《从导师反馈到论文修改路径》做一张16:9封面。只保留主标题和一句副标；大吉用红笔圈出论文中的一处逻辑断点，康康把它写成一张“下一步”卡片。不要知识模块、说明板和碎小文字。
```

### 示例 B：生活化四格解释一类错误

- 角色：`couple`
- render mode：`chibi`
- output mode：`analogy_comic`
- 较多文字：不允许
- 期望结构：疑点—误判—官方查验—点题
- 禁止：定义墙、真假方向颠倒、重复表情

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=analogy_comic and text_density=low_to_medium and panel_count=4，为“什么是一类错误”做四格生活漫画：正品包装有色差，康康草率判假，官方查验确认正品，最后点题“把本来没问题的当成有问题”。对白自然，每格最多两句，不做教学海报。
```

### 示例 C：六格讲清误解—纠正—理解

- 角色：`maomao`
- render mode：`chibi`
- output mode：`comic`
- 较多文字：不允许
- 期望结构：田野现场铺垫—快速归因—发现反例—复查—改写笔记—点题
- 禁止：六格重复姿势、纯旁白、坐着写笔记到底

```text
Use $maomao-kangkang-illustrations with character=maomao and character_render_mode=chibi and output_mode=comic and text_density=low_to_medium and panel_count=6，为“田野笔记要允许证据修正第一次猜想”做六格漫画。让毛毛先把村口路灯故障归因为维护不足，随后通过维修单、村民说法和现场复查发现三种原因，最后改写笔记并点题。每格必须有新动作，不要文字墙。
```

### 示例 D：导师与康康的论文修改

- 角色：`mentor_with_kangkang`
- render mode：`chibi`
- output mode：`comic`
- 较多文字：不允许
- 期望结构：康康提问—达集圈出断点—康康改写—记录下一步
- 禁止：多模块装配台、情侣氛围、并排摆拍

```text
Use $maomao-kangkang-illustrations with character=mentor_with_kangkang and character_render_mode=chibi and output_mode=comic and text_density=low_to_medium and panel_count=4，为“大吉给康康讲论文修改路径”做四格正文漫画。桌上只有论文、红笔和一张下一步卡片；用提问、批注、改写和确认推进情节。不要把反馈做成一堆说明卡。
```

### 示例 E：毛毛与康康共同讨论一个道理

- 角色：`couple`
- render mode：`chibi`
- output mode：`comic`
- 较多文字：不允许
- 期望结构：两人面对同一份混乱材料，通过对话和分工形成共同理解
- 禁止：甜蜜摆拍、并排读书、概念框堆叠

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=comic and text_density=low_to_medium and panel_count=4，为“共同学习不是坐在一起，而是共同修正理解”做四格漫画。毛毛提出现场细节，康康发现原框架装不下，两人交换看法并一起改写问题。关系自然克制，不要恋爱海报。
```

### 示例 F：康康单场景动作隐喻

- 角色：`kangkang`
- render mode：`chibi`
- output mode：`comic`（单场景）
- 较多文字：不允许
- 期望结构：康康修补因果链中的遗漏路径，一个动作讲清观点
- 禁止：白板讲课、流程框墙、人物居中海报

```text
Use $maomao-kangkang-illustrations with character=kangkang and character_render_mode=chibi and output_mode=comic and text_density=low and panel_count=1，为“相关不等于因果”做一张单场景正文插图。康康发现两条同时上升的轨道被一条隐藏支线共同牵动，正用手电照出这条支线。图中最多保留“相关”“隐藏因素”两个短词。
```

### 示例 G：毛毛低文字正文图

- 角色：`maomao`
- render mode：`chibi`
- output mode：`comic`（单场景）
- 较多文字：不允许
- 期望结构：毛毛把散落现场碎片装进采样盒，另一端形成一张分析卡
- 禁止：普通田野摆拍、只坐着写字、多个说明面板

```text
Use $maomao-kangkang-illustrations with character=maomao and character_render_mode=chibi and output_mode=comic and text_density=low and panel_count=1，为“田野记录不是抄写，而是把现场碎片变成可分析材料”做一张16:9正文图。毛毛把声音、地名和事件碎片放进采样盒，另一端只输出一张分析卡；不要大段文字。
```

### 示例 H：显式高信息密度对照

- 角色：`couple`
- render mode：`chibi`
- output mode：`detailed`
- 较多文字：允许，因为用户明确指定
- 期望结构：一句主观点 + 主装置 + 3-5 支点 + 综合判断区
- 禁止：杂乱 PPT、无输出区、人物遮挡结构

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=detailed and text_density=high，为“假设检验不是只看p值，而要综合判断证据、风险与功效”生成一张高信息密度观点图。本次明确允许较多图中文字：顶部一句主观点，中央判断天平，周围样本证据、H0、I类错误、II类错误、统计功效五个支点，底部综合判断区。只有用户像本例这样显式指定时才做这种图。
```

新增 `output_mode=analogy_comic`：用具体生活场景、误判、对白、纠正和最后点题解释抽象概念。它不是“可爱四格”，而是生活化情节解释工具。内部兼容 `analog_comic` 写法，但推荐统一使用 `analogy_comic`。

## 生活化类比分镜漫画

### 一类错误：把本来没问题的当成有问题

```text
Use $maomao-kangkang-illustrations with character=couple and output_mode=analogy_comic and comic_structure=four_panel and text_density=low，为“什么是一类错误”生成一张生活化分镜漫画。

类比采用“真假商品识别”，并固定检验语义：
- H0：商品是正品，没有假货问题。
- “判断有问题”：拒绝 H0，判为假货。
- 一类错误：正品被误判成假货，即把本来没问题的当成有问题。

分镜：
1. 毛毛买到一件正品，却发现包装上有一处印刷偏色：“咦，这里怎么怪怪的？”
2. 康康只看一眼偏色就很自信：“不用查了，肯定是假货。”
3. 官方验货结果显示“正品”，康康愣住：“原来只是包装批次不同……”
4. 两人重新核对完整证据，点题：“一类错误，就是把本来没问题的当成有问题。”

对白要自然，每格不超过两句。不要把一类错误写成“假货被当成真货”，那在本例固定语义下属于二类错误。
```

### 二类错误：把本来有问题的当成没问题

```text
Use $maomao-kangkang-illustrations with character=couple and output_mode=analogy_comic and comic_structure=four_panel and text_density=low，为“什么是二类错误”生成一张生活化分镜漫画。

沿用同一检验语义：
- H0：商品是正品，没有假货问题。
- “判断没问题”：不拒绝 H0，暂时按正品处理。
- 二类错误：假货被误当成正品，即把本来存在的问题当成不存在。

分镜：
1. 毛毛拿到一件实际是假货的商品，发现接缝松、编号也模糊：“要不要再查一下？”
2. 康康只看见一张“正品”贴纸：“有标签呢，应该没事。”
3. 官方验货显示“仿品”，康康扶眼镜：“这回真是只看标签了。”
4. 两人把贴纸、编号和做工一起核对，点题：“二类错误，就是把本来有的问题当成没问题。”

对白要像日常交流，不要朗读定义。所有分镜必须沿用同一套 H0 和真假映射。
```

### 假设检验：不能只看 p 值

```text
Use $maomao-kangkang-illustrations with character=couple and output_mode=analogy_comic and comic_structure=four_panel and text_density=low，为“假设检验不是只看 p 值，而是在证据、风险与功效之间做综合判断”生成一张生活化分镜漫画。

分镜：
1. 康康只盯着一个亮起的“p 值按钮”，手已经伸向“下结论”开关：“数字够小，直接按？”
2. 毛毛抱着“证据强度”“I 类错误”“II 类错误”“统计功效”几张卡片跑来：“等等，这几张还没看呢。”
3. 两人把卡片逐一放进判断机器；毛毛整理证据，康康校准风险和功效旋钮。
4. 机器输出“综合判断”，两人看向结果：“不能只盯着一个指标，要把证据、风险和功效放在一起判断。”

先在 shot list 中写清 mapping：p 值按钮=单一统计信号；卡片=其他判断依据；判断机器=综合推断过程；输出=结合证据与风险后的谨慎结论。不要把 p 值画成能自动证明 H0 真假的按钮。
```

### 田野记录：从碎片到可分析材料

```text
Use $maomao-kangkang-illustrations with character=couple and output_mode=analogy_comic and comic_structure=three_panel and text_density=low，为“田野记录不是简单抄笔记，而是把现场碎片转化为可分析材料”生成一张生活化分镜漫画。

分镜：
1. 毛毛面对录音、地名、人物、事件和乱便签，揉揉额头：“都记下来了，怎么还是一团乱？”
2. 康康展开“现象—机制—解释”三层框架：“先别急着抄整齐，我们给它们找位置。”
3. 毛毛分类现场细节，康康连接关系，两人得到可分析材料卡。点题：“记录不是堆碎片，而是把碎片整理成能分析的结构。”

要求有明显的“先乱—再分—再连”推进。不要画成两个人并排写笔记。
```

## Q 版调用规则

默认 `character_render_mode=chibi`。只有用户明确要求“不要 Q 版、非 Q 版、正常动漫比例、normal”时才切换为 `normal`；正式、学术或严肃不触发切换。

Q 版是表达亲和化，不是信息弱化。`detailed`、`comic`、`analogy_comic` 的结构要求保持不变。

已验收参考：`assets/references/chibi/chibi_couple_ip_sheet_final.png` 用于双角色 IP 身份校准；`chibi_high_density_hypothesis_testing_final.png` 是当前 Q 版能力旗舰样例；`chibi_type_ii_error_analogy_comic_final.png` 用于校准完整的误判—纠正—点题分镜。参考其结构、角色保真、Q 版比例和表达逻辑，不机械复制。

### 示例 1：Q 版双角色 IP 设定图

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi，生成一张毛毛与康康的 Q 版情侣 IP 设定图。

要求保留毛毛的侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹裙、白鞋，以及康康的短黑发、眼镜、蓝衬衫、黑裤、白鞋。采用约 2.5-4 头身，展示双人全身造型、2-4 个表情、联合配色和一组克制互动。不要做普通人物缩小版、纯头像贴纸或甜腻情侣海报。
```

### 示例 2：Q 版高信息密度假设检验图

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=detailed，为“假设检验不是只看 p 值，而是在证据、风险与功效之间做综合判断”生成一张 Q 版高信息密度观点图。

保留一句明确主观点、判断天平或分析机器、样本证据/原假设/I 类错误/II 类错误/统计功效五个支点和综合判断输出区。毛毛整理证据，康康校准装置。Q 版人物不能盖过主结构，不要做成可爱海报。
```

### 示例 3：Q 版康康回归解释图

```text
Use $maomao-kangkang-illustrations with character=kangkang and character_render_mode=chibi and output_mode=detailed，为“回归分析不是只看显著性，而要结合系数方向、大小、稳健性和理论解释”生成一张 Q 版观点解释图。

康康保持眼镜、蓝衬衫、黑裤和白鞋，以小型 Q 版行动者操作回归诊断台。保留主观点、方向/大小/稳健性/理论解释模块和结论输出区。不要白板讲课，不要只有康康可爱头像。
```

### 示例 4：Q 版田野记录轻漫画

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=comic，为“田野记录不是简单抄笔记，而是把现场碎片转化为可分析材料”生成一张 Q 版轻漫画配图。

使用 3-4 格动作推进：毛毛收集现场碎片，康康展开分析框架，两人共同完成归类和连接。每格有新的动作或物件变化，使用少量自然对白。不要画成重复表情或并排写笔记。
```

### 示例 5：Q 版二类错误生活类比漫画

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=analogy_comic，为“什么是二类错误”生成一张 Q 版生活化类比分镜漫画。

用“假货被误当成正品”做类比，固定 H0 为“商品没有问题”。四格必须包含：具体验货场景、只看标签的误判、完整检查揭示仿品、自然对白和最后点题“二类错误：把本来存在的问题当成不存在”。不要做普通情侣小剧场。
```

### 示例 6：Q 版不能只看 p 值类比漫画

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi and output_mode=analogy_comic，为“假设检验不能只看 p 值，而要综合判断证据、风险与功效”生成一张 Q 版生活化类比漫画。

用“验货不能只看一次扫码结果”做类比。四格呈现：康康盯着单次信号准备下结论；毛毛补充编号、做工、批次和检测能力；两人完成综合检查；最后输出综合判断并点题。Q 版表情可以更明显，但不要把 p 值画成真相按钮，不要做成教学海报。
```

## character=maomao：自然、阅读、田野、生活、轻学术

```text
Use $maomao-kangkang-illustrations with character=maomao 为下面这篇中文文章生成 3 张毛毛单人正文配图。
风格：清新自然、轻学术、柔和生活感。毛毛要保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹长裙、白色休闲鞋。
请先提取每张图的 text_anchor、core_problem、concept_structure、visual_metaphor。
不要只画毛毛坐在田野里写笔记；要让她通过采样、归类、标注、连接或转换动作，把正文里的概念结构变得可见。

<粘贴文章>
```

## character=kangkang：方法论、学术汇报、知识解释、研究工作流

```text
Use $maomao-kangkang-illustrations with character=kangkang 为下面这份方法论内容生成 4 张康康单人正文配图。
风格：温和理性、干净学术。康康要保留短黑发、眼镜、蓝色衬衫、黑色长裤、白色鞋子。
请把复杂观点转译成拆解装置、因果路径、校准工具、断桥修补、变量漏斗或分层抽屉。
不要画“康康站在白板前讲解”；康康只能通过拆解、连接、校准、修补或分拣动作参与概念结构。

<粘贴文章>
```

## character=couple：共同学习、共同调研、一起阅读、记录生活

```text
Use $maomao-kangkang-illustrations with character=couple 为下面这篇关于共同成长的文章生成 3 张毛毛 & 康康情侣同框正文配图。
二人关系要温柔、自然、克制，但不能只是甜蜜同框或一起学习摆拍。
请让毛毛和康康共同完成一个解释动作：毛毛收集现场碎片，康康放入分析框架；或二人一起修补断裂路径、整理混乱便签、显影隐藏机制。
画面视觉中心应该是概念结构或隐喻装置，不是二人的亲密姿势。

<粘贴文章>
```

## character=maomao_kangkang：情侣同框别名

```text
Use $maomao-kangkang-illustrations with character=maomao_kangkang 为“一起把混乱资料整理成可行动计划”生成一张 16:9 正文配图。
不要画两个人并肩坐在桌前学习。请画一个三层整理装置：底层是散乱访谈便签，中层是“现象—机制—解释”框架，顶层输出行动计划卡片。
毛毛负责从便签堆里挑出现场细节，康康把细节放进三层框架。角色总视觉重量不超过 30%，概念装置是画面中心。
```

## character=auto：根据文章内容自动判断角色

```text
Use $maomao-kangkang-illustrations with character=auto 先不要生图。
请分析下面这篇文章适合用毛毛、康康还是情侣同框，并输出 5 张左右的 shot list。
每张图写清楚：
- 放在哪个段落后
- text_anchor
- thesis_statement
- supporting_points
- 图的主题
- 核心意思
- core_problem
- concept_structure
- visual_metaphor
- main_explanatory_device
- module_blocks
- decision_or_output_block
- information_density
- explanatory_objects
- character_mode
- selected_character
- palette_source
- relationship_mode
- character_function
- character_weight
- forbidden_layout
- 建议中文标注词

<粘贴文章>
```

## 高信息密度观点图：康康单人

```text
Use $maomao-kangkang-illustrations with character=kangkang 为一篇关于“回归分析不是只看显著性，而要结合系数方向、大小、稳健性和理论解释”的中文文章设计一张高信息密度解释图。

要求：
- teaching_poster_mode=true
- viewpoint_priority=true
- information_density=high
- thesis_statement：回归分析不是只看显著性，而是综合判断方向、大小、稳健性和理论解释。
- supporting_points：系数方向 / 效应大小 / 稳健性检查 / 变量控制 / 理论意义
- main_explanatory_device：回归诊断总控台或分析机器
- module_blocks：显著性、系数方向、效应大小、稳健性、理论解释
- decision_or_output_block：结论输出卡，显示“谨慎表述结论 / 暂不作因果断言”
- character_render_mode=normal

康康保留眼镜、蓝色衬衫、黑色长裤、白色鞋子；他在总控台旁调节模型诊断旋钮和核对输出，不要站在白板前讲课。视觉中心是分析机器和模块，不是康康。
```

## 高信息密度观点图：毛毛单人

```text
Use $maomao-kangkang-illustrations with character=maomao 为一篇关于“田野记录不是简单抄笔记，而是把现场碎片转化为可分析材料”的中文文章设计一张高信息密度解释图。

要求：
- teaching_poster_mode=true
- viewpoint_priority=true
- information_density=medium
- thesis_statement：田野记录不是抄下现场，而是把碎片转化为可分析材料。
- supporting_points：现场声音 / 地名线索 / 人物关系 / 事件过程 / 概念卡片
- main_explanatory_device：地方经验采样盒 + 转换工作台
- module_blocks：采集、筛选、标注、归类、概念化
- decision_or_output_block：可分析材料输出区，显示“概念卡片 / 事件线索 / 关系图谱”
- character_render_mode=normal

毛毛保留侧编发或侧马尾、薄荷蓝上衣、蓝白格纹裙。她负责把现场碎片放入采样盒并给线索贴标签，不要只画她坐在田野里写笔记。
```

## 高信息密度观点图：couple normal 版

```text
Use $maomao-kangkang-illustrations with character=couple 为一篇关于“共同调研不是分头收集材料，而是共同搭建解释框架”的中文文章设计一张高信息密度解释图。

要求：
- teaching_poster_mode=true
- viewpoint_priority=true
- information_density=high
- thesis_statement：共同调研的价值，是把现场细节和分析框架合成可解释的问题。
- supporting_points：现场细节 / 访谈证据 / 现象归类 / 机制分析 / 解释输出
- main_explanatory_device：三层分析框架工作台
- module_blocks：材料入口、现象层、机制层、解释层、结论卡
- decision_or_output_block：解释输出卡，显示“可解释问题 / 机制假设 / 下一步资料”
- character_render_mode=normal
- cooperation_design：毛毛整理并递送现场细节，康康把材料放入三层框架并校准解释路径。

二人关系温柔自然克制，但不要甜蜜同框或摆拍。视觉中心是三层工作台和结论路径。
```

## 高信息密度观点图：couple chibi 版

参考样例：

- `assets/references/examples/couple_chibi_hypothesis_testing_v1.png`：第一张通过验收的方向样例。
- `assets/references/examples/couple_chibi_hypothesis_testing_v2.png`：中文逻辑标签精修版推荐样例。

参考重点不是复刻人物姿势，而是保留：明确 `thesis_statement`、主解释装置、3-5 个支撑模块、综合判断区、couple + chibi 协作分工，以及“图像服务正文观点表达而不是角色摆拍”的结构。

```text
Use $maomao-kangkang-illustrations with character=couple and character_render_mode=chibi，为一篇关于“假设检验不是只看 p 值，而是综合权衡证据、原假设、I 类错误、II 类错误和统计功效”的中文文章设计一张高信息密度解释图。

要求：
- teaching_poster_mode=true
- viewpoint_priority=true
- information_density=high
- thesis_statement：假设检验不是只看 p 值，而是在证据、原假设、I 类错误、II 类错误与统计功效之间做综合判断。
- supporting_points：样本证据 / 原假设 H0 / I 类错误 / II 类错误 / 统计功效
- main_explanatory_device：判断天平 + 分析机器
- module_blocks：样本证据、原假设 H0、I 类错误、II 类错误、统计功效
- decision_or_output_block：综合判断区，显示“拒绝 H0 / 不拒绝 H0 / 需要更强证据”
- character_render_mode=chibi
- cooperation_design：毛毛负责递送和整理证据卡片，康康负责校准天平或机器并作综合判断。

整体为清新 Q 版双人协作风格。即便 Q 版也要保留主观点、主解释装置、3-5 个支撑模块和判断路径；不要变成纯可爱贴纸图。
```

## 错误与正确示例

### 因果推断

错误示例：

```text
康康站在白板旁边，白板上写着因果推断。
```

正确示例：

```text
Use $maomao-kangkang-illustrations with character=kangkang 为“因果推断要区分原因、结果和混淆因素”生成一张 16:9 正文配图。
画面中心是一个透明因果装置：三个模块分别写“原因X”“结果Y”“混淆因素C”。康康站在画面边缘，用一把小扳手校准中间被遮挡的路径，旁边有一条被剪断的虚线表示反事实。
康康保留眼镜、蓝色衬衫、黑色长裤、白色鞋子；人物不超过画面视觉重量的 30%。不要画白板讲课照。
```

### 田野经验

错误示例：

```text
毛毛坐在田野里写笔记。
```

正确示例：

```text
Use $maomao-kangkang-illustrations with character=maomao 为“田野调查要把地方经验转化成可分析材料”生成一张 16:9 正文配图。
画面中心是一个“地方经验采样盒”：田野中散落的声音、地名、人物关系和事件碎片被毛毛轻轻收进盒子，盒子另一端吐出几张可分析的概念卡片。
毛毛保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹长裙、白色休闲鞋；人物不超过画面视觉重量的 30%。不要只画田野人物场景。
```

### 共同学习

错误示例：

```text
毛毛和康康坐在桌前一起学习。
```

正确示例：

```text
Use $maomao-kangkang-illustrations with character=couple 为“共同学习不是并排读书，而是把混乱材料整理成共同理解”生成一张 16:9 正文配图。
画面中心是一套三层分析框架。底层是混乱访谈便签，中层写“现象—机制—解释”，顶层输出清晰的研究问题卡片。
毛毛负责从便签堆中挑出现场细节，康康把这些细节放进三层分析框架。二人关系温柔自然克制，不要甜蜜摆拍，不要偶像剧姿势。
```

## 单个观点生成一张毛毛图

```text
Use $maomao-kangkang-illustrations with character=maomao 为这个观点生成一张 16:9 正文配图：

真正的观察不是拍下风景，而是在风景里发现自己的问题。

请画“观察路径显影”：田野和书页交叠成一张柔和地图，几个隐藏问题点被叶片形状的标记显现出来。毛毛在地图边缘用笔贴上最后一个标记，而不是居中摆拍。
```

## 单个观点生成一张康康图

```text
Use $maomao-kangkang-illustrations with character=kangkang 为这个观点生成一张 16:9 正文配图：

方法论不是答案，而是把混乱问题稳定拆开的工具。

请画一个“问题拆解工具箱”：混乱问题像缠绕线团，被拆成概念、变量、路径、证据四个小部件。康康只在画面侧边用小工具把线团解开，人物不超过 30%，不要白板讲课。
```

## 改图：去掉标题

```text
Use $maomao-kangkang-illustrations 帮我编辑这张图。
去掉左上角的“流程图 / Workflow”标题和下划线，其他内容保持不变。
不要新增任何文字或物件。
```

## 改图：增强角色一致性但不放大人物

```text
Use $maomao-kangkang-illustrations 这张图方向对，但角色不够像设定图。
请保持核心概念结构和解释物件不变，重生成一版：毛毛要保留侧编发、薄荷蓝上衣、蓝白格纹裙；康康要保留眼镜、蓝衬衫、黑长裤。
角色仍然只是概念动作执行者，不要放大成人物海报。配色必须来自所选角色，不要回到旧黑色怪物风格。
```

## character=daji：导师办公室批改论文

适用场景：论文反馈与修改建议。角色：大吉。render mode：chibi。output mode：comic。较多文字：不允许。期望结构：桌上论文与红笔批注是主视觉，大吉圈出一处逻辑断点并递出一张下一步卡片。禁止：多模块说明板、普通办公摆拍、人物居中海报。

```text
Use $maomao-kangkang-illustrations with character=daji and character_render_mode=chibi and output_mode=comic and text_density=low and panel_count=1，为“论文修改不是改措辞，而是找到真正断掉的逻辑”生成一张16:9单场景正文图。大吉用红笔圈出论文中的一处断点，旁边只放一张“下一步”卡片；不要装配台、说明板和文字墙。
```

## character=daji：小型课堂讲优秀论文

适用场景：用户明确要求研究方法教学海报。角色：大吉。render mode：chibi。output mode：detailed。较多文字：允许，因为本例显式指定。期望结构：“优秀论文装配台”依次连接问题、方法、材料、结论，大吉负责校准与解释。禁止：只站在白板旁指字、普通讲课照、无明确观点。

```text
Use $maomao-kangkang-illustrations with character=daji and character_render_mode=chibi and output_mode=detailed and text_density=high，为“优秀论文不是材料堆积，而是问题、方法、材料与结论形成严密链条”生成一张高信息密度方法教学海报。本次明确允许较多图中文字：让大吉校准论文装配台，顶部有完整主观点，周围4个支点和一个结论区。
```

## character=daji：成长鼓励型导师海报

适用场景：学术成长与阶段反馈。角色：大吉。render mode：chibi。output mode：comic。较多文字：不允许。期望结构：大吉把批注变少的修改稿递回学生，并用一句话指出具体进步。禁止：四项进步清单、空洞励志口号、纯人物海报。

```text
Use $maomao-kangkang-illustrations with character=daji and character_render_mode=chibi and output_mode=comic and text_density=low and panel_count=1，为“成长来自一次次具体修改”生成一张导师成长反馈图。大吉把批注明显变少的修改稿递回学生，只说“这次论点稳多了”；画面靠前后稿和动作表达进步。
```

## character=auto：论文写作方法自动路由大吉

适用场景：导师口吻讲论文写作。角色：auto，应解析为大吉。render mode：chibi。output mode：auto，默认优先 comic。较多文字：不允许。期望结构：批注、提问、修改动作。禁止：无授权 detailed、路由到 couple、把正式内容自动切成 normal。

```text
Use $maomao-kangkang-illustrations with character=auto and character_render_mode=chibi and output_mode=auto，为一篇导师讲“论文写作方法、研究设计和修改训练”的中文文章设计3张低文字正文配图 shot list，先不要生图。请逐张说明为什么选择大吉，以及为什么使用单场景动作、四格或六格而不是 detailed。
```

## character=daji：给康康讲论文

适用场景：一对一导师辅导。角色：大吉为主，康康作为被指导对象。render mode：chibi。output mode：comic。期望结构：大吉批注、康康记录、修改路径发生变化。禁止：情侣氛围、两人对坐摆拍、只有对白没有论文结构。

```text
Use $maomao-kangkang-illustrations with character=daji and character_render_mode=chibi and output_mode=comic and text_density=low_to_medium and panel_count=4，为“大吉给康康讲论文：先把核心问题说清，再决定材料与方法”生成四格轻漫画。第一格康康困惑，第二格大吉圈出问题过宽，第三格康康重写并提问，第四格两人确认下一步。明确导师—学生关系。
```

## character=mentor_with_kangkang：导师辅导康康修改论文

适用场景：导师与学生共同修改。角色：大吉 + 康康。render mode：chibi。output mode：comic。较多文字：不允许。期望结构：提问、批注、改写、下一步四格推进。禁止：说明板、情侣构图、亲密摆拍、弱化导师动作。

```text
Use $maomao-kangkang-illustrations with character=mentor_with_kangkang and character_render_mode=chibi and output_mode=comic and text_density=low_to_medium and panel_count=4，为“论文修改要把导师反馈转化为可执行的下一步”生成四格导师辅导漫画。大吉用红笔圈出一处断点，康康提问、改写并记下下一步；不得误画为情侣，不要多模块文字墙。
```
