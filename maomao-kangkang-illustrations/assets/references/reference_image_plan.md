# 毛毛 / 康康参考图资产规划

本文件规划 9 张参考图，不扩大生成范围。参考图用于校准毛毛、康康、情侣同框和正文配图样例，不改变核心 prompt 逻辑。

## 目录约定

- 毛毛参考图：`assets/references/maomao/`
- 康康参考图：`assets/references/kangkang/`
- 情侣同框参考图：`assets/references/couple/`
- 正文配图样例：`assets/references/examples/`
- Skill 内部镜像：`maomao-kangkang-illustrations/assets/references/`

## 9 张参考图

| 类别 | 文件名 | 建议尺寸 | 用途 | 内容 | 质量检查标准 |
| --- | --- | --- | --- | --- | --- |
| maomao | `maomao/maomao_expression_sheet.png` | 1:1 或 4:3 | 毛毛表情与小动作设定图 | 开心、思考、认真、惊喜、安静微笑；保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹裙、白色休闲鞋 | 毛毛识别点完整；表情清楚但不夸张；白底设定表；没有高饱和霓虹或暗黑风 |
| maomao | `maomao/maomao_field_notes.png` | 16:9 | 毛毛田野记录场景参考图 | 毛毛在田野或草地边做笔记，身边有书本、笔记本、手机、叶子、帆布袋 | 自然、轻学术、治愈；留白充足；服装发型正确；不变成旅游海报 |
| maomao | `maomao/maomao_reading_scene.png` | 16:9 | 毛毛阅读与生活记录参考图 | 毛毛在书桌或窗边阅读，旁边有书、草帽、植物和笔记 | 温柔安静文艺；正文配图感；元素不过载；配色来自毛毛 palette |
| kangkang | `kangkang/kangkang_expression_sheet.png` | 1:1 或 4:3 | 康康表情与小动作设定图 | 开心、思考、认真、讲解、沉静微笑；保留短黑发、眼镜、蓝色衬衫、黑长裤、白色鞋子 | 康康识别点完整；眼镜清楚；白底设定表；表情温和理性 |
| kangkang | `kangkang/kangkang_method_board.png` | 16:9 | 康康方法论讲解参考图 | 康康在白板前讲解因果链、变量、研究设计，带书本、笔记本、钢笔、电脑 | 理性干净；柔和蓝色系；白板不要文字过多；不变成 PPT 信息图 |
| kangkang | `kangkang/kangkang_research_workflow.png` | 16:9 | 康康研究工作流参考图 | 康康在桌前整理资料、写作、分析文本或画框架图 | 清爽有秩序；轻学术；适合公众号正文配图；角色服装正确 |
| couple | `couple/couple_reading_together.png` | 16:9 | 情侣同框阅读参考图 | 毛毛和康康并肩坐着一起读资料，毛毛记录细节，康康整理框架 | 两人都保留识别点；关系温柔克制；不是第三个角色；不过度甜腻 |
| couple | `couple/couple_fieldwork_together.png` | 16:9 | 情侣同框调研参考图 | 毛毛和康康一起走在田野或城市社区调研路上，一个记录现场，一个拿资料夹讨论 | 共同成长、共同调研；自然留白；关系日常不戏剧化；联合配色正确 |
| examples | `examples/couple_article_illustration_sample.png` | 16:9 | 正文配图最终效果样例 | 毛毛和康康把混乱资料整理成清晰的问题框架，画面中有资料卡、笔记、箭头、少量中文批注 | 清新动漫正文配图；不是海报；不是复杂信息图；中文标注少且短；无旧黑色怪物风格 |
| examples | `examples/maomao_kangkang_5_scene_reference.png` | 横版拼图参考 | 五场景总览参考图 | 用户提供的 5 则场景合集：毛毛田野记录、康康方法论讲解、情侣阅读讨论、毛毛阅读生活记录、情侣共同整理结构化问题 | 作为风格和场景总览参考，不作为必须复刻的单图构图；注意其中每个小场景仍按对应角色模式拆分使用 |

## 使用规则

- 这些图是角色和场景参考，不是必须复刻的构图模板。
- 使用时先按 `character=maomao|kangkang|couple|daji|mentor_with_kangkang|auto` 选择角色，再选择相关参考图校准风格。
- 生成正文配图时只引用最相关的 1-2 张参考图，避免把参考图变成固定模板。
- `examples/maomao_kangkang_5_scene_reference.png` 是用户提供的五场景总览图，适合快速校准整体风格、角色关系和场景类型。
- 如果图像模型生成中文文字不稳定，优先减少文字数量并保留短标签。
