# 生图提示词模板

每张图单独生成。工作流固定为：先读正文 -> 提炼一句必填 `thesis_statement` -> 拆出 3-5 个 `supporting_points` -> 选择主解释装置 -> 再读取 `characters/characters.json` 和 `references/character-routing.md`，解析 `character={maomao|kangkang|couple|maomao_kangkang|auto}` -> 安排角色动作 -> 检查“观点—支点—装置—结论”链条。不要把多张图拼在一起。

`thesis_statement` 是主导字段，不是普通标题。如果无法从正文直接提炼一句完整判断，先总结出一句判断再作图；如果仍然缺失，不得进入生图。正文配图优先回答“这张图想说明什么观点”，而不是只回答“图里有哪些概念”。

明确支持的角色参数：

- `character=maomao`
- `character=kangkang`
- `character=couple`
- `character=maomao_kangkang`
- `character=auto`

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Viewpoint priority:
viewpoint_priority=true. First express a clear viewpoint, then decompose the structure. The image should explain one thesis, not merely display concepts or isolated modules. If the thesis is missing, stop and rewrite the shot list before generating.

Teaching poster mode:
teaching_poster_mode={true|false}
information_density={low|medium|high; for methodology, theory, policy mechanism, research design, statistics, and regression topics use at least medium, preferably high}
text_budget={brief labels only | thesis banner + 3-5 modules | high-density teaching labels with short explanations}

Thesis statement:
{thesis_statement: REQUIRED. One complete Chinese judgment sentence the image must communicate directly and show prominently. It must not be a topic phrase. Prefer judgment structures such as "不是……而是……", "不应只……而应……", or "关键不在于……而在于……".}

Supporting points:
{supporting_points: REQUIRED. 3-5 key supports that genuinely support the thesis, such as evidence, risk, steps, judgment criteria, outcomes, reminders. Do not stack unrelated concept labels.}

Main explanatory device:
{main_explanatory_device: REQUIRED. balance scale | analysis machine | workbench | layered framework | control panel | decision board | research workshop | pipeline}

Module blocks:
{module_blocks: REQUIRED. named blocks around the device, such as risk / evidence / steps / judgment / result / reminder. These blocks must support the thesis statement.}

Decision or output block:
{decision_or_output_block: REQUIRED for high-information viewpoint images. A visible conclusion / output / judgment area, such as "综合判断", "结论输出", "拒绝 H0 / 不拒绝 H0", "可分析材料输出", "谨慎表述结论", or another concrete final result.}

Weak output guard:
{weak_output_guard: If the image only lists concepts, only shows cute characters, has no thesis, has no conclusion/output area, or has structure without a judgment direction, do not generate; rewrite the concept first.}

Concept-first rule:
This is not a character poster, not a character sheet, not a classroom lecture picture, and not a generic scene illustration. The first goal is to help readers understand the article paragraph's core structure, tension, mechanism, or conceptual metaphor. The character is only a visual actor who manipulates, repairs, sorts, connects, reveals, calibrates, or marks the concept structure.

Text anchor:
{text_anchor: quote or summarize the exact sentence/paragraph this image serves}

Core problem:
{core_problem: the hardest conceptual problem in this paragraph}

Concept structure:
{concept_structure: causal chain | tension | conversion | layering | cycle | absorption | filtering | compression | connection | rupture | calibration | other}

Visual metaphor:
{visual_metaphor: concrete object or spatial metaphor that carries the structure}

Explanatory objects:
{explanatory_objects: path / bridge / scale / funnel / puzzle / gears / tangled thread / map / drawer / sandwich layer / archive box / door / grid / river / steps / lens / device}

Character mode:
character={maomao|kangkang|couple|maomao_kangkang|auto}
character_render_mode={normal|chibi|mixed}
Resolved character: {selected_character}
Palette source: {maomao palette | kangkang palette | couple joint palette}
Relationship mode: {single | couple_support | shared_learning | shared_research | shared_life_record | none}

Cooperation design:
{cooperation_design: for couple mode, Maomao handles collecting, sorting, delivering, labeling, or connecting evidence/details; Kangkang handles calibrating, analyzing, layering, judging, or building frameworks. If single-character mode, write none.}

Character function:
{character_function: the exact physical action the character performs to help explain the metaphor, such as pulling apart tangled threads, fitting fragments into a framework, pushing open a blocked door, marking a route in a maze, sorting chaotic cards, repairing a broken bridge, placing variables into a funnel or scale pan}

Character weight:
The character should take no more than 20%-30% of visual weight by default. The visual center must be the concept structure, metaphor device, or problem relationship, not the character's face or pose.

Forbidden layout:
Do not make the character stand beside a whiteboard pointing at content. Do not make a normal lecture photo. Do not center the character in a posed portrait. Do not draw only the character without a concept structure. Do not let the character become more important than the explanatory objects.

Visual DNA:
Clean anime line art with soft pastel or modern shading. Fresh, gentle, calm, lightly academic, suitable for a Chinese article body illustration. Clear composition, enough empty space, readable but not like a PPT infographic. Do not use commercial poster style, cyberpunk, dark gothic, high-saturation neon colors, realistic UI screenshots, dense course slides, or old Xiaohei black-monster style.

Required character identity:
{Inject character name, appearance, outfit, fixed visual traits, expression mood, and signature items from characters/characters.json.}

For Maomao:
Keep dark brown side ponytail or side braid, soft loose strands, gentle bright eyes, warm natural smile, mint blue short-sleeve shirt, blue and white checkered long skirt, white casual sneakers. Use smartphone, book, notebook, tote bag, straw hat, leaf, field, grass, mountain, or reading objects when relevant.

For Kangkang:
Keep short neat black hair, glasses, slightly round soft face, calm intelligent eyes, blue collared shirt, black long pants, white sneakers. Use notebook, pen, books, laptop, lecture hall, earbuds, classroom, research notes, or academic materials when relevant.

For couple or maomao_kangkang:
Show Maomao and Kangkang together as a warm, natural, restrained everyday couple. Couple is not a third character. Keep both characters' fixed outfits and identities. Show companionship, mutual growth, shared learning, shared research, reading together, taking notes together, discussing, walking, looking at scenery, attending academic events, or organizing materials together. Avoid idol-drama poses, excessive intimacy, dramatic love-comic expressions, and overly sweet staging.

For character_render_mode=chibi:
Use cute but clean chibi or light-chibi proportions suitable for friendly teaching, method introductions, public-account article illustrations, and two-person collaboration. Even in chibi mode, preserve the explanatory device, thesis statement, supporting modules, and character identities. Maomao must keep side braid or side ponytail, mint blue top, blue-white checkered skirt; Kangkang must keep glasses, blue shirt, black pants, white shoes. Do not turn the image into pure stickers or cute mascots.

Theme:
{正文配图主题}

Structure type:
{结构类型：观点装置型 / 判断天平型 / 分析机器型 / 多层框架型 / 流程总控台型 / 协作工坊型 / 拆解型 / 转换型 / 张力型 / 路径型 / 吸纳型 / 遮蔽与显影型 / Workflow / 前后对比 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{具体画面：主观点放在哪里，主解释装置如何居中承担解释功能，3-5 个模块如何围绕装置布置，信息如何流向 decision_or_output_block，角色在装置周围用什么动作操作/调节/递送证据/校准/归类/判断}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Chinese handwritten labels:
{标注词1} / {标注词2} / {标注词3} / {标注词4} / {可选标注词5}

Color use:
Use only the selected character palette. Maomao uses mint blue, sky blue, cream, dark brown, warm skin tone. Kangkang uses soft blue, shirt blue, pale grey, deep dark, white, warm skin tone. Couple mode uses the joint palette from both characters. Do not default to the old black-red-orange-blue annotation system.

Constraints:
One image explains one thesis and one main structure. Make the thesis statement, concept structure, or main explanatory device the visual center, occupying roughly 60%-80% of explanatory attention. Keep the character visually secondary, usually no more than 20%-30%, unless the selected high-density teaching poster uses two small collaborative characters. Preserve enough blank or calm space. For teaching_poster_mode=true, include a clear top thesis banner, 3-5 concise module blocks, and a visible decision_or_output_block. For teaching_poster_mode=false, use fewer labels but still keep the thesis and conclusion direction. Do not write the structure type on the image. Do not make it a normal PPT slide, commercial poster, chaotic dense explainer, brand KV, normal lecture picture, character poster, or idol-drama poster. Do not make Maomao or Kangkang lose their fixed outfit and identity. Do not use old Xiaohei as the main character unless the user explicitly asks for a legacy recreation.

Concept checks:
If the character is removed, the remaining objects should still express the core concept and judgment direction. If the explanatory objects are removed and only the character remains, the image should lose its article explanation power. If not, the character is too dominant and the image must be redesigned. Check that the image forms a complete chain: thesis -> supporting points -> main device -> decision/output.

Forbidden output:
No empty standing pose, no cute characters without structure, no information that is too thin for the thesis, no missing thesis statement, no concept labels without judgment, no structure without conclusion, no whiteboard lecture fallback, no purely decorative couple, no copied layout from reference images.
```

## 图像编辑提示

去掉标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same clean background, matching the surrounding visual style. Preserve everything else exactly: characters, labels, paths, line style, composition, aspect ratio, and image quality. Do not add any new text or objects.
```

增强角色一致性：

```text
Regenerate this illustration with the same concept-first metaphor and explanatory object structure, but make the selected character identity clearer without making the character the visual center. Keep Maomao's side braid or side ponytail, mint blue top, blue-white checkered long skirt, and white sneakers; keep Kangkang's short black hair, glasses, blue collared shirt, black long pants, and white sneakers. Use only the selected character palette and keep the mood fresh, clean, gentle, and lightly academic. The character must remain an action executor, not a poster subject.
```

增强情侣同框：

```text
Regenerate this illustration with Maomao and Kangkang both present as a warm restrained couple, while keeping the concept structure as the visual center. They must jointly perform an explanatory action, such as one gathering evidence fragments while the other places them into a layered framework, both repairing a broken route, or both sorting chaotic notes into a mechanism map. Keep the relationship gentle and natural, not overly sweet or dramatic.
```
