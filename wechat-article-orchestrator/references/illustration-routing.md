# 配图锚点、角色与 Q 版路由

## 三条独立轴

- `output_mode`：选择 `detailed`、`comic`、`analogy_comic`。
- `character`：选择 `maomao`、`kangkang`、`couple`、`daji`、`mentor_with_kangkang`。
- `character_render_mode`：全局默认锁定 `chibi`，不参与普通内容路由。

不要把 Q 版误写成 output mode，也不要因为 detailed 或学术内容自动使用 normal。

## Q 版解析优先级

按以下顺序解析，前项优先：

1. 用户明确 `character_render_mode=normal` -> `normal`。
2. 用户明确“不要 Q 版”“非 Q 版”“正常动漫比例” -> `normal`。
3. 用户明确 `character_render_mode=chibi` 或 Q 版触发词 -> `chibi`。
4. 用户指定 `character_render_mode=auto` -> `chibi`。
5. 用户未指定 -> `chibi`。

“正式、严肃、学术、机制图、高信息密度”均不是 normal 触发词。

## 全局继承

每个 image task 必须同时记录：

```text
global_character_render_mode
image_character_render_mode
explicit_user_render_override
```

默认 `image_character_render_mode == global_character_render_mode == chibi`。如果不同，必须满足：

- `allow_per_image_override=true`
- `explicit_user_render_override` 非空
- 原始用户请求可定位

## output_mode 路由

先记录 `explicit_high_density_request`：只有用户明确要求“高信息密度、教学海报、结构化解释、概念结构图、观点图、知识卡片、信息图、图上较多解释”或同义需求时才为 `true`。学术、正式、复杂、方法论、机制等词本身不能把它设为 `true`。

默认构图优先级：单场景动作隐喻 -> 四格漫画 -> 六格漫画 -> `detailed`。选择能完整表达观点的最轻方案；若能通过“误解—行动—纠正—点题”讲清，就不要先做文字框结构图。封面保持一个主场景，不自动做成漫画格子。

### `detailed`

只在 `explicit_high_density_request=true`，或用户明确要求讲清多层机制/结构时优先。适合理论、机制、研究设计、政策工具、研究发现、流程与条件关系的高密度表达。Q 版仍需：

- 一句主观点
- 一个主解释装置或主结构
- 3-5 个支点
- 结论或输出区
- 角色功能动作，而不是站桩

### `comic`

适合田野互动、人物选择、轻叙事转折和行动过程。Q 版仍需：

- 动作推进
- 至少一个转折
- 少量自然对白或清楚动作关系
- 最后能回到文章观点
- 默认四格，必要时六格；封面不自动分格

### `analogy_comic`

适合误区、统计概念、真假判断和抽象定义。Q 版仍需：

- 生活场景
- 初始误判
- 纠正或揭示
- 自然对白
- 最后点题
- 四格默认节拍为“问题/误区—初步判断—纠正/证据—点题”；六格可增加场景铺垫和角色消化理解

## 文本预算路由

- 封面：`text_density=low`、`caption_budget=one_short_line`、`dialogue_preferred=false`、`panel_count=1`、`cover_text_budget=minimal`。
- 正文单场景：`text_density=low`、`caption_budget=one_short_line`、`panel_count=1`。
- 正文漫画：`text_density=low_to_medium`、`caption_budget=panel_takeaway_only`、`dialogue_preferred=true`、`panel_count=4|6`。
- 详细观点图：仅显式请求时使用 `text_density=high`、`caption_budget=expanded`。

每张计划图必须记录 `mode_selection_reason`，以及在未显式要求高文字量时的 `low_text_strategy_reason`。封面若出现大面积小字、复杂标签和密集模块，路由即失败。

## character 路由

- `maomao`：自然、田野、生活观察、人物细节、阅读与经验材料。
- `kangkang`：统计、方法论、理论、制度机制、公共议题与分析判断。
- `couple`：经验采集与分析判断需要协作；共同学习、共同调研或双重认知分工。
- `daji`：导师指导、论文批改、方法训练、课堂讲解、答辩准备、学术成长与鼓励反馈。
- `mentor_with_kangkang`：大吉明确指导康康修改论文、回答问题、校准研究设计或回顾进步。

couple 不是第三个人。毛毛负责采集、整理、递送和标注经验；康康负责校准、分层、分析和判断。不得只做甜蜜同框。

大吉不替代康康：内容强调研究者自己拆解统计、方法和机制时仍选 `kangkang`；强调导师讲解、批注、评价、训练和引导时选 `daji`。`mentor_with_kangkang` 必须读作导师—学生，大吉负责解释、批注、指引和反馈，康康负责记录、思考、提问和修改；不得出现情侣语义。

导师场景同样遵守少文字硬默认。普通论文反馈优先红笔批注、康康提问、桌上论文、修改箭头和一张“下一步”卡片；除非用户明确要求论文结构图或方法教学海报，不得自动做成多模块说明板。

## 锚点价值检查

配图前回答：

1. 对应哪一个标题和原文摘录？
2. 图要解决哪个理解困难？
3. 为什么文字不足以快速表达？
4. 删除这张图是否明显降低理解？
5. 是否与其他计划图重复？

第五问为“是”或第四问为“否”时，删除该图。

## 每图显式调用

`skill_invocation` 不得省略 Q 版参数：

```text
Use $maomao-kangkang-illustrations with character=kangkang and character_render_mode=chibi and output_mode=detailed ...
```

若 plan 出现 `normal`，validator 必须查到明确用户要求，否则判定不合格。
