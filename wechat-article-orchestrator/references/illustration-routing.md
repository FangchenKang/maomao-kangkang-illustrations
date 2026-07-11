# 配图锚点、角色与 Q 版路由

## 三条独立轴

- `output_mode`：选择 `detailed`、`comic`、`analogy_comic`。
- `character`：选择 `maomao`、`kangkang`、`couple`。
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

### `detailed`

适合理论、机制、研究设计、政策工具、研究发现、流程与条件关系。Q 版仍需：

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

### `analogy_comic`

适合误区、统计概念、真假判断和抽象定义。Q 版仍需：

- 生活场景
- 初始误判
- 纠正或揭示
- 自然对白
- 最后点题

## character 路由

- `maomao`：自然、田野、生活观察、人物细节、阅读与经验材料。
- `kangkang`：统计、方法论、理论、制度机制、公共议题与分析判断。
- `couple`：经验采集与分析判断需要协作；共同学习、共同调研或双重认知分工。

couple 不是第三个人。毛毛负责采集、整理、递送和标注经验；康康负责校准、分层、分析和判断。不得只做甜蜜同框。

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
