# Prompt Examples

下面这些 prompt 可以直接复制到 Codex 里使用。当前 skill 目录和调用名仍是 legacy 路径 `$ian-xiaohei-illustrations`，但默认视觉已经切换为毛毛 / 康康双角色个人 IP。

## character=maomao：自然、阅读、田野、生活、轻学术

```text
Use $ian-xiaohei-illustrations with character=maomao 为下面这篇中文文章生成 3 张毛毛单人正文配图。
风格：清新自然、轻学术、柔和生活感。毛毛要保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹长裙、白色休闲鞋。
主题优先选择阅读、田野观察、生活记录、温柔表达。每张图只讲一个核心结构。

<粘贴文章>
```

## character=kangkang：方法论、学术汇报、知识解释、研究工作流

```text
Use $ian-xiaohei-illustrations with character=kangkang 为下面这份方法论内容生成 4 张康康单人正文配图。
风格：温和理性、干净学术、适合课堂和知识解释。康康要保留短黑发、眼镜、蓝色衬衫、黑色长裤、白色鞋子。
请把复杂观点拆成可读的图，不要做 PPT 信息图或复杂架构图。

<粘贴文章>
```

## character=couple：共同学习、共同调研、一起阅读、记录生活

```text
Use $ian-xiaohei-illustrations with character=couple 为下面这篇关于共同成长的文章生成 3 张毛毛 & 康康情侣同框正文配图。
二人关系要温柔、自然、克制，可以一起阅读、一起做笔记、一起讨论、一起调研、一起看风景。
不要过度甜腻，不要偶像剧姿势，不要把 couple 画成第三个角色。

<粘贴文章>
```

## character=maomao_kangkang：情侣同框别名

```text
Use $ian-xiaohei-illustrations with character=maomao_kangkang 为“一起把混乱资料整理成可行动计划”生成一张 16:9 正文配图。
画面中毛毛负责观察和记录，康康负责归纳和解释。二人并肩在书桌前整理资料，关系克制自然。
```

## character=auto：根据文章内容自动判断角色

```text
Use $ian-xiaohei-illustrations with character=auto 先不要生图。
请分析下面这篇文章适合用毛毛、康康还是情侣同框，并输出 5 张左右的 shot list。
每张图写清楚：
- 放在哪个段落后
- 图的主题
- 核心意思
- 结构类型
- character_mode
- selected_character
- palette_source
- relationship_mode
- 角色在图里承担什么表达动作
- 建议中文标注词

<粘贴文章>
```

## 单个观点生成一张毛毛图

```text
Use $ian-xiaohei-illustrations with character=maomao 为这个观点生成一张 16:9 正文配图：

真正的观察不是拍下风景，而是在风景里发现自己的问题。

画面要清新、安静、自然。毛毛拿着笔记本在田野边记录，中文标注最多 5 个。
```

## 单个观点生成一张康康图

```text
Use $ian-xiaohei-illustrations with character=kangkang 为这个观点生成一张 16:9 正文配图：

方法论不是答案，而是把混乱问题稳定拆开的工具。

画面要温和理性、轻学术。康康在白板前拆解问题，中文标注短一点。
```

## 改图：去掉标题

```text
Use $ian-xiaohei-illustrations 帮我编辑这张图。
去掉左上角的“流程图 / Workflow”标题和下划线，其他内容保持不变。
不要新增任何文字或物件。
```

## 改图：增强角色一致性

```text
Use $ian-xiaohei-illustrations 这张图方向对，但角色不够像设定图。
请保持核心意思不变，重生成一版：毛毛要保留侧编发、薄荷蓝上衣、蓝白格纹裙；康康要保留眼镜、蓝衬衫、黑长裤。
配色必须来自所选角色，不要回到旧黑色怪物风格。
```
