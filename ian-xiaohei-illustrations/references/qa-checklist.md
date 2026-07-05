# QA Checklist

## 必过项

- 是 16:9 横版。
- 已正确解析 `character=maomao|kangkang|couple|maomao_kangkang|auto`。
- 明确支持 `character=maomao`、`character=kangkang`、`character=couple`、`character=maomao_kangkang`、`character=auto`。
- `character=auto` 的选择理由符合 `references/character-routing.md`。
- 角色外貌、服装、元素和配色符合 `characters/characters.json`。
- 画面是清新、干净、动漫手绘、轻学术正文配图。
- 一张图只讲一个核心结构。
- 中文标注少、短、能读。
- 配色来自所选角色或 couple 联合配色。
- 没有默认回到旧小黑、黑色实心怪物或旧红橙蓝批注体系。

## 毛毛检查

- 深棕侧编发或侧马尾清楚。
- 浅薄荷蓝短袖上衣清楚。
- 蓝白格纹长裙清楚。
- 白色休闲鞋清楚。
- 气质清新、自然、温柔、治愈、轻学术。

## 康康检查

- 短黑发清楚。
- 眼镜清楚。
- 蓝色衬衫清楚。
- 黑色长裤清楚。
- 白色鞋子清楚。
- 气质理性、温和、认真、学术、友善。

## 情侣同框检查

- couple 没有被画成第三个独立角色。
- 毛毛和康康都出现，并保留各自固定识别点。
- 关系是温柔、自然、克制、共同成长。
- 互动像一起阅读、讨论、做笔记、散步、调研、看风景、参加学术活动或整理资料。
- 不过度甜腻、不偶像剧化、不过度亲密、不强烈戏剧化。

## 参考图检查

- 毛毛单人图可参考 `assets/references/maomao/maomao_expression_sheet.png`、`maomao_field_notes.png`、`maomao_reading_scene.png`。
- 康康单人图可参考 `assets/references/kangkang/kangkang_expression_sheet.png`、`kangkang_method_board.png`、`kangkang_research_workflow.png`。
- 情侣同框图可参考 `assets/references/couple/couple_reading_together.png`、`couple_fieldwork_together.png`。
- 正文配图最终效果可参考 `assets/references/examples/couple_article_illustration_sample.png`。
- 五场景总览可参考 `assets/references/examples/maomao_kangkang_5_scene_reference.png`，用于校准整体风格、角色关系和典型场景范围。
- 参考图只用于校准角色、场景、配色和关系氛围，不要求复刻构图。

## 失败信号

出现以下情况，重生成或局部编辑：

- 角色选错，或没有遵循用户显式 `character=...`。
- 毛毛发型、服装或配色跑偏。
- 康康眼镜、蓝衬衫、黑长裤或白鞋缺失。
- couple 被画成第三个人物或两个陌生人。
- 画面像 PPT、课程课件、正式流程图。
- 元素太多、箭头太多、节点太多。
- 文字变成大段解释。
- 高饱和霓虹、暗黑、赛博、商业海报感。
- 旧小黑、黑色实心怪物、旧黑白红橙蓝批注体系重新出现。
- 中文错字严重或标注不可读。

## 迭代方法

- 角色不准：重新注入 `characters/characters.json` 的外貌、服装、固定识别点。
- 配色跑偏：明确只使用当前角色 palette。
- 太复杂：删节点，只保留一个动作和 3-5 个短标注。
- 太 PPT：去掉标题、边框、整齐网格和过多箭头，改成生活/学习场景。
- 情侣太甜：改成并肩阅读、一起做笔记、一起讨论或共同调研。
- 文字错：优先局部编辑；错得多就重生成并减少标注数量。

## 交付判断

高质量图应该让读者先感到清新自然，然后 1 秒内看懂文章里的核心结构。角色不是装饰，而是在承担表达动作。
