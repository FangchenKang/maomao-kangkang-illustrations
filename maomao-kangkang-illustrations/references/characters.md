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

同框配色融合毛毛的薄荷蓝 / 天空蓝 / 奶油色与康康的柔和蓝 / 深灰黑 / 白色。不要回到旧黑色怪物主体或旧红橙蓝批注体系。

## Q 版与轻 Q 版

`character_render_mode=chibi` 或 `mixed` 只改变人物比例、轮廓和亲和感，不改变角色身份或解释任务。`normal` 仍是默认；`auto` 只有在用户明确说 Q版、可爱一点、萌一点、轻漫画、小剧场、卡通一点、更亲和、漫画风或分镜感时才解析为 `chibi`。

- Q 版使用约 2.5-4 头身，头部更大、四肢更短、脸型与五官更圆润、表情更明显。
- Q 版不是普通人物缩小版，也不是 generic cute mascot。
- 毛毛 Q 版仍保留侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹裙、白色休闲鞋。
- 康康 Q 版仍保留眼镜、蓝色衬衫、黑色长裤、白色鞋子。
- Q 版适合角色/IP 展示、双人协作、轻教学、方法入门、高信息密度观点图和生活化类比漫画。
- `detailed + chibi` 仍必须有主观点、主解释装置、3-5 个支点和结论区。
- `comic + chibi` 仍必须有动作推进和少量对白。
- `analogy_comic + chibi` 仍必须有生活场景、误判、纠正、对白和最后点题。
- 双人 Q 版推荐分工：毛毛采集、整理、递送、标注、连接经验细节；康康校准、分析、分层、判断、搭建框架。
- couple Q 版必须体现共同完成任务或共同面对情境，不要只做甜蜜摆拍。

## Q 版参考图校准说明

以下参考图是正式成功样例。它们用于校准方法，不是复刻模板：

- `assets/references/chibi/chibi_couple_ip_sheet.png`：双角色 Q 版 IP 设定。重点学习角色全身比例、表情变化、基础服装、联合配色和情侣身份；不要复制原图排版。
- `assets/references/chibi/chibi_high_density_hypothesis_testing.png`：Q 版高信息密度观点图。重点学习 Q 版角色如何缩小为功能性行动者，同时保留主观点、主装置、模块和输出区。
- `assets/references/chibi/chibi_analogy_comic_authentication_story.png`：Q 版生活化类比漫画。重点学习角色如何在具体日常场景中经历误判、检查、揭示和点题；不要复制原商品或对白。

已通过真实出图验收的 final 样例：

- `assets/references/chibi/chibi_couple_ip_sheet_final.png`：双角色 Q 版身份与服装保真校准。
- `assets/references/chibi/chibi_high_density_hypothesis_testing_final.png`：Q 版高信息密度观点图旗舰样例。
- `assets/references/chibi/chibi_type_ii_error_analogy_comic_final.png`：Q 版 analogy_comic 角色与分镜保真样例。

只学习这些图的角色保真、短头身比例、协作关系与表达方法，不机械复制构图。

共同校准原则：

- 毛毛与康康在缩短头身后仍必须一眼可识别。
- 可爱感来自圆润比例、表情和动作节奏，不来自删除服装细节或夸张幼态。
- Q 版人物服务 IP 识别、知识结构或故事推进，不能只负责装饰。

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
- `assets/references/chibi/chibi_couple_ip_sheet.png`：双角色 Q 版 IP 设定校准。
- `assets/references/chibi/chibi_high_density_hypothesis_testing.png`：Q 版高信息密度观点图校准。
- `assets/references/chibi/chibi_analogy_comic_authentication_story.png`：Q 版生活化类比漫画校准。
- `assets/references/editorial-series/`：24 张公共议题编辑图，按 `references/editorial-series.md` 选择，用于校准高信息密度观点、机制装置、公共场景和双人协作，不用于覆盖角色基础设定。

使用参考图时，只选择与当前 `character` 和文章场景最相关的 1-2 张作为校准，不要把参考图当成必须复刻的构图模板。

## Legacy Note

仓库目录名、Skill 名和调用名统一为 `maomao-kangkang-illustrations`。默认角色、默认配色、默认 prompt 和 QA 均使用毛毛 / 康康体系。
