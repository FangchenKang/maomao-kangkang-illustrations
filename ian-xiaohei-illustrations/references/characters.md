# 角色设定

角色配置的权威入口是 `characters/characters.json`。本文只提供可读说明；执行时以 JSON 为准。

## 毛毛 Maomao

毛毛是女性个人 IP 角色，气质清新、温柔、聪慧、治愈、亲和。她适合自然、生活、阅读、田野、轻学术、柔和表达、日常观察和文艺感内容。

固定识别点：

- 深棕色侧编发或侧马尾，带少量自然碎发。
- 柔和脸型，明亮眼神，自然笑容。
- 浅薄荷蓝短袖上衣。
- 蓝白格纹长裙。
- 白色休闲鞋。
- 可搭配手机、书本、笔记本、帆布袋、草帽、叶子、山野、草地、田野。

优先使用薄荷蓝、天空蓝、奶油色、深棕和暖肤色。不要让毛毛变成高饱和霓虹、暗黑哥特、赛博风或夸张搞笑角色。

## 康康 Kangkang

康康是男性个人 IP 角色，气质理性、温和、认真、友善、沉稳、聪慧。适合知识解释、方法论、课堂、学术汇报、公共议题、研究工作流和理性表达内容。

固定识别点：

- 短黑发。
- 戴眼镜。
- 脸型偏圆润柔和，神情温和理性。
- 蓝色衬衫。
- 黑色长裤。
- 白色鞋子。
- 可搭配眼镜、笔记本、钢笔、书本、电脑、耳机、学术讲堂、课堂、研究资料。

优先使用柔和蓝、衬衫蓝、深灰黑、浅灰白和暖肤色。不要让康康变成街头涂鸦、暗黑幻想、高饱和霓虹或攻击性表情。

## 情侣同框 Couple

`couple` 不是第三个独立人物，而是毛毛和康康共同出现时的关系、互动、构图、配色和使用场景设定。

情侣同框时：

- 毛毛必须保留浅薄荷蓝上衣、蓝白格纹裙、侧编发或侧马尾、清新自然气质。
- 康康必须保留蓝色衬衫、黑色长裤、白色鞋子、眼镜、温和理性气质。
- 关系表达应温柔、自然、清新、克制。
- 重点是陪伴、共同成长、一起学习、一起调研、一起阅读、一起记录生活。
- 可以并肩坐着、一起看书、一起讨论、一起散步、一起做笔记、一起看风景、一起参加学术活动。
- 不要夸张恋爱漫画、强烈偶像剧姿势、过度亲密或过度戏剧化表达。

同框配色融合毛毛的薄荷蓝 / 天空蓝 / 奶油色与康康的柔和蓝 / 深灰黑 / 白色。不要回到旧小黑黑色主体或旧红橙蓝批注体系。

## Q 版与轻 Q 版

`character_render_mode=chibi` 或 `mixed` 只改变人物比例和亲和感，不改变角色身份或解释任务。

- 毛毛 Q 版仍保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹裙、白色休闲鞋。
- 康康 Q 版仍保留眼镜、蓝色衬衫、黑色长裤、白色鞋子。
- Q 版适合双人协作、轻教学、方法入门和公众号配图。
- 即便使用 Q 版，画面仍必须有主观点、主解释装置和模块，不能变成纯可爱贴纸图。
- 双人 Q 版推荐分工：毛毛采集、整理、递送、标注、连接经验细节；康康校准、分析、分层、判断、搭建框架。

## 参考图资产

角色基础图位于 `assets/characters/`：

- `assets/characters/maomao.png`：毛毛单人总设定。
- `assets/characters/kangkang.png`：康康单人总设定。
- `assets/characters/maomao_kangkang_couple.png`：毛毛 & 康康情侣关系总设定；不是第三个角色。

补充参考图位于 `assets/references/`：

- `assets/references/maomao/maomao_expression_sheet.png`：毛毛表情与小动作。
- `assets/references/maomao/maomao_field_notes.png`：毛毛田野记录场景。
- `assets/references/maomao/maomao_reading_scene.png`：毛毛阅读与生活记录场景。
- `assets/references/kangkang/kangkang_expression_sheet.png`：康康表情与小动作。
- `assets/references/kangkang/kangkang_method_board.png`：康康方法论讲解场景。
- `assets/references/kangkang/kangkang_research_workflow.png`：康康研究工作流场景。
- `assets/references/couple/couple_reading_together.png`：情侣同框阅读场景。
- `assets/references/couple/couple_fieldwork_together.png`：情侣同框调研场景。
- `assets/references/examples/couple_article_illustration_sample.png`：正文配图最终效果样例。
- `assets/references/examples/maomao_kangkang_5_scene_reference.png`：用户提供的五场景总览参考图，覆盖毛毛、康康和情侣同框的典型使用场景。
- `assets/references/examples/hypothesis_testing_poster.png`：高信息密度教育海报型参考图，重点参考其结构方法：明确主观点、主解释装置、多个信息支点、角色参与但不喧宾夺主。

使用参考图时，只选择与当前 `character` 和文章场景最相关的 1-2 张作为校准，不要把参考图当成必须复刻的构图模板。

## Legacy Note

仓库目录名 `ian-xiaohei-illustrations/` 暂时保留为 legacy 安装路径，方便现有调用和文档链接不被突然破坏。默认角色、默认配色、默认 prompt 和 QA 已切换到毛毛 / 康康体系。
