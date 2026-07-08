# Prompt Examples

下面这些 prompt 可以直接复制到 Codex 里使用。当前 skill 目录和调用名仍是 legacy 路径 `$ian-xiaohei-illustrations`，但默认视觉已经切换为毛毛 / 康康双角色个人 IP。

新默认原则：正文配图先服务观点，再服务概念结构，最后才安排角色。请先写出一句完整的 `thesis_statement`，再找 `supporting_points`、`text_anchor`、`core_problem`、`concept_structure` 和 `visual_metaphor`，再让毛毛、康康或 couple 作为动作执行者进入画面。禁止普通站桩、白板讲课照、人物居中摆拍或只画好看的场景。

升级后的高信息密度模式：可以生成“观点表达型解释图 / 教学海报型配图 / 结构化论证图”。`thesis_statement` 是硬约束，不是可选标题；它必须是一句判断，最好使用“不是……而是……”“不应只……而应……”这类结构。请先写 `thesis_statement`，再拆 3-5 个 `supporting_points`，选择一个 `main_explanatory_device`，补上 `decision_or_output_block`，再决定单人或双人协作。复杂主题可用 `teaching_poster_mode=true` 和 `information_density=high`。

## character=maomao：自然、阅读、田野、生活、轻学术

```text
Use $ian-xiaohei-illustrations with character=maomao 为下面这篇中文文章生成 3 张毛毛单人正文配图。
风格：清新自然、轻学术、柔和生活感。毛毛要保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹长裙、白色休闲鞋。
请先提取每张图的 text_anchor、core_problem、concept_structure、visual_metaphor。
不要只画毛毛坐在田野里写笔记；要让她通过采样、归类、标注、连接或转换动作，把正文里的概念结构变得可见。

<粘贴文章>
```

## character=kangkang：方法论、学术汇报、知识解释、研究工作流

```text
Use $ian-xiaohei-illustrations with character=kangkang 为下面这份方法论内容生成 4 张康康单人正文配图。
风格：温和理性、干净学术。康康要保留短黑发、眼镜、蓝色衬衫、黑色长裤、白色鞋子。
请把复杂观点转译成拆解装置、因果路径、校准工具、断桥修补、变量漏斗或分层抽屉。
不要画“康康站在白板前讲解”；康康只能通过拆解、连接、校准、修补或分拣动作参与概念结构。

<粘贴文章>
```

## character=couple：共同学习、共同调研、一起阅读、记录生活

```text
Use $ian-xiaohei-illustrations with character=couple 为下面这篇关于共同成长的文章生成 3 张毛毛 & 康康情侣同框正文配图。
二人关系要温柔、自然、克制，但不能只是甜蜜同框或一起学习摆拍。
请让毛毛和康康共同完成一个解释动作：毛毛收集现场碎片，康康放入分析框架；或二人一起修补断裂路径、整理混乱便签、显影隐藏机制。
画面视觉中心应该是概念结构或隐喻装置，不是二人的亲密姿势。

<粘贴文章>
```

## character=maomao_kangkang：情侣同框别名

```text
Use $ian-xiaohei-illustrations with character=maomao_kangkang 为“一起把混乱资料整理成可行动计划”生成一张 16:9 正文配图。
不要画两个人并肩坐在桌前学习。请画一个三层整理装置：底层是散乱访谈便签，中层是“现象—机制—解释”框架，顶层输出行动计划卡片。
毛毛负责从便签堆里挑出现场细节，康康把细节放进三层框架。角色总视觉重量不超过 30%，概念装置是画面中心。
```

## character=auto：根据文章内容自动判断角色

```text
Use $ian-xiaohei-illustrations with character=auto 先不要生图。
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
Use $ian-xiaohei-illustrations with character=kangkang 为一篇关于“回归分析不是只看显著性，而要结合系数方向、大小、稳健性和理论解释”的中文文章设计一张高信息密度解释图。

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
Use $ian-xiaohei-illustrations with character=maomao 为一篇关于“田野记录不是简单抄笔记，而是把现场碎片转化为可分析材料”的中文文章设计一张高信息密度解释图。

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
Use $ian-xiaohei-illustrations with character=couple 为一篇关于“共同调研不是分头收集材料，而是共同搭建解释框架”的中文文章设计一张高信息密度解释图。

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
Use $ian-xiaohei-illustrations with character=couple and character_render_mode=chibi，为一篇关于“假设检验不是只看 p 值，而是综合权衡证据、原假设、I 类错误、II 类错误和统计功效”的中文文章设计一张高信息密度解释图。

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
Use $ian-xiaohei-illustrations with character=kangkang 为“因果推断要区分原因、结果和混淆因素”生成一张 16:9 正文配图。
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
Use $ian-xiaohei-illustrations with character=maomao 为“田野调查要把地方经验转化成可分析材料”生成一张 16:9 正文配图。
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
Use $ian-xiaohei-illustrations with character=couple 为“共同学习不是并排读书，而是把混乱材料整理成共同理解”生成一张 16:9 正文配图。
画面中心是一套三层分析框架。底层是混乱访谈便签，中层写“现象—机制—解释”，顶层输出清晰的研究问题卡片。
毛毛负责从便签堆中挑出现场细节，康康把这些细节放进三层分析框架。二人关系温柔自然克制，不要甜蜜摆拍，不要偶像剧姿势。
```

## 单个观点生成一张毛毛图

```text
Use $ian-xiaohei-illustrations with character=maomao 为这个观点生成一张 16:9 正文配图：

真正的观察不是拍下风景，而是在风景里发现自己的问题。

请画“观察路径显影”：田野和书页交叠成一张柔和地图，几个隐藏问题点被叶片形状的标记显现出来。毛毛在地图边缘用笔贴上最后一个标记，而不是居中摆拍。
```

## 单个观点生成一张康康图

```text
Use $ian-xiaohei-illustrations with character=kangkang 为这个观点生成一张 16:9 正文配图：

方法论不是答案，而是把混乱问题稳定拆开的工具。

请画一个“问题拆解工具箱”：混乱问题像缠绕线团，被拆成概念、变量、路径、证据四个小部件。康康只在画面侧边用小工具把线团解开，人物不超过 30%，不要白板讲课。
```

## 改图：去掉标题

```text
Use $ian-xiaohei-illustrations 帮我编辑这张图。
去掉左上角的“流程图 / Workflow”标题和下划线，其他内容保持不变。
不要新增任何文字或物件。
```

## 改图：增强角色一致性但不放大人物

```text
Use $ian-xiaohei-illustrations 这张图方向对，但角色不够像设定图。
请保持核心概念结构和解释物件不变，重生成一版：毛毛要保留侧编发、薄荷蓝上衣、蓝白格纹裙；康康要保留眼镜、蓝衬衫、黑长裤。
角色仍然只是概念动作执行者，不要放大成人物海报。配色必须来自所选角色，不要回到旧黑色怪物风格。
```
