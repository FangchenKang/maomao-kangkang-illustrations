# 生图提示词模板

每张图单独生成。先判断用户是否显式要求高信息密度或较多图中文字，再解析 `output_mode={detailed|comic|analogy_comic|auto}`；兼容 `analog_comic` 写法，但内部统一为 `analogy_comic`。不要把多张图拼在一起。

- `detailed`：仅在用户显式要求高信息密度、教学海报、结构化解释、知识图、观点图、信息图，或明确要讲清多层机制/结构时优先；再执行“观点—支点—装置—结论”。
- `comic`：用低文字、动作和短分镜表达一个判断。
- `analogy_comic`：先读正文 -> 确定抽象概念 -> 找生活类比 -> 建立映射 -> 设计误判与揭示 -> 默认拆成四格，必要时六格 -> 写自然对白 -> 最后一格点题。

默认少文字是硬约束：用户没有显式高密度要求时，禁止堆叠标签、说明板、碎小文字和概念框。封面最多“主标题 + 一句副标/点题短句”；正文单场景图只用少量关键词或短对白；漫画文字只放在对话气泡、短旁白和最后点题。复杂或学术主题本身不能把 `text_density` 提升为 `high`。

## 通用路由与文本预算字段

```yaml
asset_type: cover | body_illustration | comic | teaching_poster | ip_sheet
explicit_high_density_request: false
output_mode: auto | comic | analogy_comic | detailed
text_density: low | low_to_medium | high
caption_budget: none | one_short_line | panel_takeaway_only | expanded
dialogue_preferred: false
panel_count: 1 | 4 | 6
cover_text_budget: minimal | expanded
mode_selection_reason: 为什么该模式比其他模式更适合当前内容
low_text_strategy_reason: 未显式要求高文字量时，如何让动作、场景或分镜承担表达
```

默认解析：

- 封面：`text_density=low`、`caption_budget=one_short_line`、`dialogue_preferred=false`、`panel_count=1`、`cover_text_budget=minimal`。
- 正文单场景动作隐喻：`text_density=low`、`caption_budget=one_short_line`、`panel_count=1`。
- 正文漫画：`text_density=low_to_medium`、`caption_budget=panel_takeaway_only`、`dialogue_preferred=true`、`panel_count=4`；需要更完整铺垫和理解过程时为 `6`。
- 高信息密度观点图：只有 `explicit_high_density_request=true` 时才设置 `text_density=high`、`caption_budget=expanded`，并优先 `detailed`。

所有模式都要先明确内部观点。`detailed` 把 `thesis_statement` 显著写在图上；`analogy_comic` 不在开头直接念定义，而由 `final_takeaway` 在最后一格点破。正文配图优先回答“这张图想说明什么”，而不是只回答“图里有哪些概念”。

明确支持的角色参数：

- `character=maomao`
- `character=kangkang`
- `character=couple`
- `character=maomao_kangkang`
- `character=daji`
- `character=mentor_with_kangkang`
- `character=auto`

## 渲染模式解析

先解析输出模式，再独立解析渲染模式：

- `character_render_mode=normal`：正常动漫比例，仅在用户明确要求时使用。
- `character_render_mode=chibi`：明显 Q 版比例，约 2.5-4 头身；头部更大、四肢更短、脸型和五官更圆润、表情更明显。
- `character_render_mode=auto`：默认返回 `chibi`；只有用户明确说“不要 Q 版、正常动漫比例、normal”时返回 `normal`。
- `character_render_mode=mixed`：保留兼容；主图 normal、局部 chibi。除非用户明确要求，不自动选择。

`chibi` 必须真正改变人物比例和轮廓语言，不能只是把 normal 人物缩小。它只让表达更亲和，不降低信息或故事要求：

- `detailed + chibi`：保留显著主观点、主解释装置、3-5 个支点模块和结论输出区。
- `comic + chibi`：保留动作推进、场景变化和少量自然对白。
- `analogy_comic + chibi`：保留具体生活场景、误判、纠正、对白和最后点题。
- `IP sheet + chibi`：保留基本造型、表情、配色、互动和角色说明，不强制使用正文解释装置。

身份保真是硬约束：

- 毛毛：深棕侧编发或侧马尾、浅薄荷蓝上衣、蓝白格纹裙、白鞋、温柔明亮。
- 康康：短黑发、眼镜、蓝衬衫、黑裤、白鞋、理性温和。
- couple：二人共同完成解释动作或面对一个小情境；角色设定图可以展示克制的陪伴互动，但不要甜腻摆拍。
- daji：大吉执行解释、批注、引导、鼓励、校准、讲解、点评或反馈；不得只是站在白板旁。
- mentor_with_kangkang：大吉主导指导动作，康康记录、思考、提问或修改；必须读作导师—学生关系，不能误读成情侣。
- 禁止 generic cute mascot、纯头像贴纸、无辨识度儿童角色、过度幼态或只有可爱没有内容。

Q 版参考只用于方法校准：

- `assets/references/chibi/chibi_couple_ip_sheet.png`
- `assets/references/chibi/chibi_high_density_hypothesis_testing.png`
- `assets/references/chibi/chibi_analogy_comic_authentication_story.png`

### Q 版角色设定图模板

当用户明确要求 Q 版 IP 设定图时，使用下面的特殊交付模板，不强制套用正文主装置：

```text
Generate one polished chibi character IP sheet.

output_mode=auto
asset_type=chibi_ip_sheet
character={maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang}
character_render_mode=chibi

Show:
- one clear full-body base design for each selected character
- 2-4 expression or gesture studies
- fixed hairstyle, outfit, shoes, personality and palette
- for couple mode, one restrained interaction that communicates companionship
- concise names and identity notes only when useful

Chibi constraints:
Use 2.5-4-head-tall proportions, larger heads, shorter limbs and rounder facial features. Preserve all identity markers. Do not create generic mascots, toddler-like characters, pure head stickers, excessive romance posing, or unrelated article-explanation devices.

Reference method:
Use assets/references/chibi/chibi_couple_ip_sheet.png only to calibrate proportion, identity grouping, expressions, palette and relationship language. Do not copy its layout.
```

## 生活类比漫画字段

当 `output_mode=analogy_comic` 时，填写以下字段：

```yaml
output_mode: analogy_comic
concept_to_explain: 要解释的抽象概念
everyday_analogy: 承载概念的具体生活类比
scenario_setup: 故事发生的具体生活场景
mistaken_judgment: 角色一开始做错的判断、误解或草率行动
correction_or_reveal: 后面如何纠正、揭示或让后果出现
analogy_mapping:
  everyday_elements: 生活情节中的对象、信号、判断和检查
  abstract_correspondence: 它们分别对应抽象概念中的什么
storyboard_panels:
  - panel: 1
    beat: 场景建立
  - panel: 2
    beat: 误判或草率行动
  - panel: 3
    beat: 后果、纠正或揭示
  - panel: 4
    beat: 理解与点题
dialogue_lines:
  - panel: 1
    lines: 每格最多两句自然对白
final_takeaway: 最后一格把故事和抽象概念对应起来的一句短话
comic_structure: four_panel | six_panel | two_panel | three_panel
realism_level: 日常 | 轻夸张 | 漫画化
teaching_goal: 读者看完后应理解什么
text_density: low_to_medium
caption_budget: panel_takeaway_only
dialogue_preferred: true
panel_count: 4 | 6
forbidden_output:
  - 只做概念贴纸
  - 没有生活情境或情节推进
  - 没有对白
  - 没有误判与纠正
  - 没有最后点题
  - 生活类比与抽象概念映射错误
  - 变成普通情侣小剧场
```

### analogy_comic 工作流

1. 确定 `concept_to_explain`。
2. 找到能承载关键关系的 `everyday_analogy`。
3. 先写 `analogy_mapping`，把抽象概念中的关键关系逐一映射到生活情境。
4. 设计 `mistaken_judgment`。
5. 设计 `correction_or_reveal`。
6. 默认拆成四格 `storyboard_panels`；需要增加情节铺垫和角色消化理解时使用六格。只有用户显式要求极简时才使用 2-3 格。
7. 为每格写简短 `dialogue_lines`。
8. 最后一格必须出现 `final_takeaway`，把故事映射回概念。
9. 检查读者是否能通过情节自然理解概念，而不是靠最后一句硬念定义。

`analogy_mapping` 必须先在 shot list 中明确，即使不全部写进最终图。遇到真假商品类比时，至少说明：“真货/假货”分别对应什么，“误判为有问题/无问题”对应什么，“只看一个标签”对应什么，“综合检查”对应什么。统计学类比必须先固定原假设和“阳性”判断的含义，禁止在不同分镜中偷偷换定义。

### 对话自然性

- `dialogue_lines` 要像日常说话，不像课本念定义。
- 每格对白尽量不超过两句，每句尽量短。
- 可以有轻微幽默、吐槽、惊讶或顿悟。
- 不要为了搞笑牺牲概念准确性。
- `final_takeaway` 可以比普通对白更明确，但仍应简短自然。

### analogy_comic 生图模板

```text
Generate one standalone 16:9 horizontal Chinese analogy comic for an article.

Output mode:
output_mode=analogy_comic
comic_structure={four_panel|six_panel|two_panel|three_panel}
realism_level={日常|轻夸张|漫画化}
text_density=low_to_medium
caption_budget=panel_takeaway_only
dialogue_preferred=true
panel_count={4|6}

Concept to explain:
{concept_to_explain}

Everyday analogy and mapping:
{everyday_analogy}
{analogy_mapping: list each everyday element and its abstract counterpart. Keep the mapping statistically and logically accurate.}

Scenario:
{scenario_setup}

Story progression:
{mistaken_judgment}
{correction_or_reveal}
{storyboard_panels: four or six distinct beats with visible progression, not repeated poses}

Dialogue:
{dialogue_lines: no more than two short natural lines per panel; allow mild humor or surprise without sacrificing accuracy}

Final takeaway:
{final_takeaway: REQUIRED in the final panel. Connect the story back to the abstract concept in one concise sentence.}

Teaching goal:
{teaching_goal}

Character mode:
character={maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang|auto}
character_render_mode={normal|chibi|mixed|auto}
{Inject fixed appearance, outfit, palette, relationship, and cooperation rules from characters/characters.json.}

Chibi execution:
{If resolved character_render_mode=chibi, use 2.5-4-head-tall proportions, larger heads, shorter limbs, rounder facial features and clearer expressions. Preserve every identity marker. Chibi changes rendering language only; it must not remove the everyday setting, mistaken judgment, correction/reveal, dialogue, or final takeaway.}

Composition:
Use four clearly ordered panels by default: question/misconception -> initial judgment or wrong reaction -> correction/evidence/mentor explanation -> understanding and takeaway. For six panels, add concrete setup and a character-processing beat without padding or repeated expressions. Show a concrete everyday environment and functional actions. Preserve enough visual continuity to recognize the same objects and characters across panels.

Forbidden output:
No concept stickers, no abstract empty background, no repeated character posing, no missing dialogue, no missing correction, no missing final takeaway, no textbook-definition dialogue, no ordinary romantic couple skit, no cute stickers without concept mapping, and no inaccurate statistical analogy.
```

## 高信息密度详细模式模板

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Output mode:
output_mode=detailed
explicit_high_density_request=true

Viewpoint priority:
viewpoint_priority=true. First express a clear viewpoint, then decompose the structure. The image should explain one thesis, not merely display concepts or isolated modules. If the thesis is missing, stop and rewrite the shot list before generating.

Teaching poster mode:
teaching_poster_mode={true|false}
information_density={medium|high; use high only because the user explicitly requested a high-information viewpoint image, teaching poster, structural explainer, knowledge diagram, infographic, or equivalent}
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
character={maomao|kangkang|couple|maomao_kangkang|daji|mentor_with_kangkang|auto}
character_render_mode={normal|chibi|mixed|auto}
Resolved character: {selected_character}
Resolved render mode: {normal|chibi|mixed}
Palette source: {maomao palette | kangkang palette | couple joint palette | daji palette | mentor-student joint palette}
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
Clean anime line art with soft pastel or modern shading. Fresh, gentle, calm, lightly academic, suitable for a Chinese article body illustration. Clear composition, enough empty space, readable but not like a PPT infographic. Do not use commercial poster style, cyberpunk, dark gothic, high-saturation neon colors, realistic UI screenshots, dense course slides, or any legacy black-monster style.

Required character identity:
{Inject character name, appearance, outfit, fixed visual traits, expression mood, and signature items from characters/characters.json.}

For Maomao:
Keep dark brown side ponytail or side braid, soft loose strands, gentle bright eyes, warm natural smile, mint blue short-sleeve shirt, blue and white checkered long skirt, white casual sneakers. Use smartphone, book, notebook, tote bag, straw hat, leaf, field, grass, mountain, or reading objects when relevant.

For Kangkang:
Keep short neat black hair, glasses, slightly round soft face, calm intelligent eyes, blue collared shirt, black long pants, white sneakers. Use notebook, pen, books, laptop, lecture hall, earbuds, classroom, research notes, or academic materials when relevant.

For couple or maomao_kangkang:
Show Maomao and Kangkang together as a warm, natural, restrained everyday couple. Couple is not a third character. Keep both characters' fixed outfits and identities. Show companionship, mutual growth, shared learning, shared research, reading together, taking notes together, discussing, walking, looking at scenery, attending academic events, or organizing materials together. Avoid idol-drama poses, excessive intimacy, dramatic love-comic expressions, and overly sweet staging.

For character_render_mode=chibi:
Use clear but clean chibi proportions, about 2.5-4 heads tall, with larger heads, shorter limbs, rounder contours and more legible expressions. Do not merely shrink normal-proportioned characters. Preserve the explanatory device, thesis statement, 3-5 supporting modules, decision/output block, and character identities. Maomao must keep side braid or side ponytail, mint blue top, blue-white checkered skirt, white shoes and gentle bright mood; Kangkang must keep short black hair, glasses, blue shirt, black pants, white shoes and calm rational mood. Do not turn the image into pure stickers, generic cute mascots, toddler-like characters, or a cute poster without explanatory content.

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
One image explains one thesis and one main structure. Make the thesis statement, concept structure, or main explanatory device the visual center, occupying roughly 60%-80% of explanatory attention. Keep the character visually secondary, usually no more than 20%-30%, unless the selected high-density teaching poster uses two small collaborative characters. Preserve enough blank or calm space. For teaching_poster_mode=true, include a clear top thesis banner, 3-5 concise module blocks, and a visible decision_or_output_block. For teaching_poster_mode=false, use fewer labels but still keep the thesis and conclusion direction. Do not write the structure type on the image. Do not make it a normal PPT slide, commercial poster, chaotic dense explainer, brand KV, normal lecture picture, character poster, or idol-drama poster. Do not make Maomao or Kangkang lose their fixed outfit and identity. Do not introduce any legacy black-monster character; use only the selected Maomao, Kangkang, or couple identity.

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
