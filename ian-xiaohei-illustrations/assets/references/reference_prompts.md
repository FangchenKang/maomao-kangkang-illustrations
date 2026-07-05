# Reference Image Prompts

These prompts are ready for image generation. Use the existing character reference images as identity references when the image tool supports references:

- Maomao reference: `assets/characters/maomao.png`
- Kangkang reference: `assets/characters/kangkang.png`
- Couple reference: `assets/characters/maomao_kangkang_couple.png`

Do not generate more than these 9 planned images unless the user explicitly asks.

Additional user-provided composite reference:

- `assets/references/examples/maomao_kangkang_5_scene_reference.png`
- Purpose: five-scene overview for style and scenario calibration, covering Maomao field notes, Kangkang methodology explanation, couple reading/discussion, Maomao reading/life-recording, and couple article-illustration structure.
- This image is a provided reference, not a generated target prompt. Use it to calibrate style and scenario variety, then select the closest single-scene prompt below when generating new assets.

## 1. maomao_expression_sheet.png

Output path: `assets/references/maomao/maomao_expression_sheet.png`

Suggested size: 1:1 or 4:3

Prompt:

```text
Use case: illustration-story
Asset type: character reference sheet
Primary request: Create a clean anime character expression and small-action sheet for Maomao.
Reference identity: Use Maomao from assets/characters/maomao.png as the identity reference.
Subject: Maomao, a young adult female personal IP character with dark brown side ponytail or side braid, soft loose strands, soft oval face, gentle bright eyes, warm natural smile.
Outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white casual sneakers.
Composition/framing: white background character design sheet with five small full-body or half-body poses arranged neatly: 开心, 思考, 认真, 惊喜, 安静微笑.
Style/medium: fresh clean anime line art, soft pastel shading, gentle and lightly academic.
Color palette: mint blue #CBE8E3, sky blue #A8C7E6, cream #FFF2E6, dark brown #4A3A33, warm skin #FFE6D6.
Text: short Chinese labels only if stable: "开心", "思考", "认真", "惊喜", "安静微笑".
Constraints: keep Maomao's side ponytail or side braid, mint top, blue-white checkered skirt, white sneakers; white background; no complex props.
Avoid: cyberpunk, dark gothic, neon colors, overly exaggerated comedy, aggressive expression, old black-monster style, watermark.
```

Quality check:

- Maomao's hair, top, skirt, and shoes are recognizable.
- Five expressions/actions are visually distinct but gentle.
- White background and clean design-sheet layout.

## 2. maomao_field_notes.png

Output path: `assets/references/maomao/maomao_field_notes.png`

Suggested size: 16:9

Prompt:

```text
Use case: illustration-story
Asset type: scene reference for Chinese article illustration
Primary request: Create a 16:9 Maomao field-notes scene reference.
Reference identity: Use Maomao from assets/characters/maomao.png as the identity reference.
Scene/backdrop: soft field or grass edge with light natural space, a few leaves and distant greenery, not crowded.
Subject: Maomao sitting or kneeling near the field, writing notes in a notebook. Nearby are a book, smartphone, leaves, and a canvas tote bag.
Outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white casual sneakers, dark brown side braid or side ponytail.
Style/medium: fresh anime illustration, natural, healing, lightly academic, suitable for article body illustration.
Composition/framing: wide 16:9 with generous blank space for article use; Maomao is the clear subject but not poster-like.
Color palette: mint blue, sky blue, cream, dark brown, warm skin tone, soft grass green as a supporting natural color.
Constraints: keep Maomao's fixed outfit and gentle mood; include field notes feeling; keep props simple.
Avoid: tourism poster, overly romantic scene, high saturation, dense infographic, old black-monster style, watermark.
```

Quality check:

- Field-notes action is clear.
- Natural and lightly academic rather than travel-poster style.
- Enough blank space remains.

## 3. maomao_reading_scene.png

Output path: `assets/references/maomao/maomao_reading_scene.png`

Suggested size: 16:9

Prompt:

```text
Use case: illustration-story
Asset type: scene reference for Chinese article illustration
Primary request: Create a 16:9 Maomao reading and life-record scene reference.
Reference identity: Use Maomao from assets/characters/maomao.png as the identity reference.
Scene/backdrop: quiet desk or window-side reading corner with soft daylight, books, straw hat, small plant, notebook, and pen.
Subject: Maomao reading at the desk or by the window, gently taking notes.
Outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white casual sneakers, dark brown side braid or side ponytail.
Style/medium: warm clean anime illustration, gentle, quiet, literary, fresh natural feeling.
Composition/framing: 16:9 article illustration with calm negative space and simple props.
Color palette: mint blue, sky blue, cream, dark brown, warm skin tone.
Constraints: preserve Maomao's fixed outfit and face mood; keep the image suitable as a body illustration rather than a cover poster.
Avoid: cluttered desk, neon colors, dramatic lighting, excessive text, old black-monster style, watermark.
```

Quality check:

- Reading and life-record mood is clear.
- Props support the scene but do not dominate.
- Maomao remains on model.

## 4. kangkang_expression_sheet.png

Output path: `assets/references/kangkang/kangkang_expression_sheet.png`

Suggested size: 1:1 or 4:3

Prompt:

```text
Use case: illustration-story
Asset type: character reference sheet
Primary request: Create a clean anime character expression and small-action sheet for Kangkang.
Reference identity: Use Kangkang from assets/characters/kangkang.png as the identity reference.
Subject: Kangkang, a young adult male personal IP character with short neat black hair, glasses, slightly round soft face, calm intelligent eyes, gentle smile.
Outfit: blue collared shirt, black long pants, white sneakers.
Composition/framing: white background character design sheet with five small full-body or half-body poses arranged neatly: 开心, 思考, 认真, 讲解, 沉静微笑.
Style/medium: clean anime line art with soft modern shading, calm academic mood.
Color palette: soft blue #8FB6E3, shirt blue #6E97CC, pale grey #E6E9EE, deep dark #222426, white #FFFFFF, warm skin #F5D7C8.
Text: short Chinese labels only if stable: "开心", "思考", "认真", "讲解", "沉静微笑".
Constraints: keep short black hair, glasses, blue shirt, black pants, white sneakers; white background; no complex props.
Avoid: street graffiti, dark fantasy, high-saturation neon, overly comedic distortion, aggressive expression, old black-monster style, watermark.
```

Quality check:

- Kangkang's glasses, hair, blue shirt, black pants, and white shoes are recognizable.
- Expressions/actions are calm and academic.
- White background and clean reference-sheet layout.

## 5. kangkang_method_board.png

Output path: `assets/references/kangkang/kangkang_method_board.png`

Suggested size: 16:9

Prompt:

```text
Use case: scientific-educational
Asset type: method explanation scene reference for Chinese article illustration
Primary request: Create a 16:9 Kangkang methodology explanation scene.
Reference identity: Use Kangkang from assets/characters/kangkang.png as the identity reference.
Scene/backdrop: clean classroom or study room with a whiteboard.
Subject: Kangkang standing beside a whiteboard, calmly explaining causal chain, variables, and research design with simple boxes and arrows. Add books, notebook, pen, and laptop nearby.
Outfit: blue collared shirt, black long pants, white sneakers, glasses.
Style/medium: clean anime illustration, rational, academic, gentle, soft blue palette.
Composition/framing: 16:9 with Kangkang and whiteboard balanced; board marks should be simple and sparse.
Color palette: soft blue, shirt blue, pale grey, deep dark, white, warm skin tone.
Text: if any, only short labels such as "变量", "因果", "设计"; keep labels minimal.
Constraints: not a PPT infographic; preserve Kangkang's fixed outfit and calm expression.
Avoid: dense technical diagram, too many arrows, high-saturation neon, dark style, old black-monster style, watermark.
```

Quality check:

- Method explanation action is clear.
- Whiteboard is sparse and readable.
- Kangkang remains warm and rational.

## 6. kangkang_research_workflow.png

Output path: `assets/references/kangkang/kangkang_research_workflow.png`

Suggested size: 16:9

Prompt:

```text
Use case: productivity-visual
Asset type: research workflow scene reference for Chinese article illustration
Primary request: Create a 16:9 Kangkang research workflow scene.
Reference identity: Use Kangkang from assets/characters/kangkang.png as the identity reference.
Scene/backdrop: clean desk with research materials, laptop, books, pen, note cards, and a simple framework sketch.
Subject: Kangkang sitting at the desk organizing materials, writing, analyzing text, or drawing a simple framework.
Outfit: blue collared shirt, black long pants, white sneakers, glasses.
Style/medium: clean anime illustration, orderly, light academic, suitable for public-account article body illustration.
Composition/framing: wide 16:9 with calm negative space; no crowded information wall.
Color palette: soft blue, shirt blue, pale grey, deep dark, white, warm skin tone.
Text: optional very short labels only: "资料", "分析", "框架".
Constraints: preserve Kangkang's identity; show workflow clearly with few props.
Avoid: complex dashboard, PPT slide, realistic UI screenshot, neon colors, old black-monster style, watermark.
```

Quality check:

- Research workflow is clear and orderly.
- Scene is suitable for article body use.
- Props remain supportive, not overwhelming.

## 7. couple_reading_together.png

Output path: `assets/references/couple/couple_reading_together.png`

Suggested size: 16:9

Prompt:

```text
Use case: illustration-story
Asset type: couple interaction scene reference for Chinese article illustration
Primary request: Create a 16:9 Maomao and Kangkang reading-together scene.
Reference identity: Use assets/characters/maomao_kangkang_couple.png as the couple relationship reference; keep Maomao and Kangkang identities from their single-character references.
Scene/backdrop: quiet desk, library corner, or window-side reading space.
Subjects: Maomao and Kangkang sit side by side reading materials. Maomao records details in a notebook; Kangkang organizes the framework on paper.
Maomao outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white sneakers, side ponytail or side braid.
Kangkang outfit: blue collared shirt, black long pants, white sneakers, glasses.
Style/medium: fresh clean anime illustration, gentle, natural, restrained, shared learning mood.
Composition/framing: 16:9 with warm everyday companionship, enough blank space, not a poster.
Color palette: couple joint palette with mint blue, sky blue, cream, soft blue, deep dark, white.
Constraints: couple is not a third character; keep both identities; show shared reading and note-taking.
Avoid: overly romantic idol-drama pose, excessive intimacy, dramatic love-comic expression, neon colors, old black-monster style, watermark.
```

Quality check:

- Both characters are present and recognizable.
- Interaction is shared reading, not exaggerated romance.
- Joint palette is gentle and restrained.

## 8. couple_fieldwork_together.png

Output path: `assets/references/couple/couple_fieldwork_together.png`

Suggested size: 16:9

Prompt:

```text
Use case: illustration-story
Asset type: couple fieldwork scene reference for Chinese article illustration
Primary request: Create a 16:9 Maomao and Kangkang fieldwork-together scene.
Reference identity: Use assets/characters/maomao_kangkang_couple.png as the couple relationship reference; keep Maomao and Kangkang identities from their single-character references.
Scene/backdrop: field path or quiet urban community research route, with natural blank space and simple background.
Subjects: Maomao and Kangkang walk together during fieldwork. One records现场 notes; the other holds a folder and discusses findings.
Maomao outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white sneakers, side ponytail or side braid.
Kangkang outfit: blue collared shirt, black long pants, white sneakers, glasses.
Style/medium: clean anime illustration, mutual growth, shared research, natural and lightly academic.
Composition/framing: 16:9, gentle movement, clear but not crowded.
Color palette: couple joint palette with mint blue, sky blue, cream, soft blue, deep dark, white, natural greens as support.
Text: no long text; optional short labels such as "记录", "讨论", "现场".
Constraints: restrained everyday couple dynamic; preserve both fixed outfits.
Avoid: travel poster, idol-drama pose, excessive intimacy, high-saturation colors, old black-monster style, watermark.
```

Quality check:

- Joint fieldwork action is readable.
- Relationship is supportive and restrained.
- Scene keeps natural blank space.

## 9. couple_article_illustration_sample.png

Output path: `assets/references/examples/couple_article_illustration_sample.png`

Suggested size: 16:9

Prompt:

```text
Use case: infographic-diagram
Asset type: final article illustration sample
Primary request: Create a 16:9 Chinese article body illustration sample showing Maomao and Kangkang turning messy materials into a clear problem framework.
Reference identity: Use assets/characters/maomao_kangkang_couple.png as the relationship reference; keep Maomao and Kangkang fixed outfits and identities.
Scene/backdrop: clean desk or wall with scattered material cards on one side and an organized problem framework on the other.
Subjects: Maomao sorts observation notes and details; Kangkang arranges research framework cards. They work together calmly.
Maomao outfit: mint blue short-sleeve shirt, blue and white checkered long skirt, white sneakers, side ponytail or side braid.
Kangkang outfit: blue collared shirt, black long pants, white sneakers, glasses.
Style/medium: fresh clean anime article illustration, light academic, structured but not PPT-like.
Composition/framing: 16:9 body illustration with a simple left-to-right transformation, sparse arrows, clear negative space.
Color palette: couple joint palette; use gentle arrows and soft cards, not red-orange-blue legacy annotations.
Text: only a few short Chinese labels if stable: "资料", "问题", "框架", "下一步".
Constraints: not a poster, not a dense infographic, not a complex architecture diagram. Couple mode means Maomao and Kangkang together, not a third character.
Avoid: excessive text, too many arrows, idol-drama romance, old black-monster style, watermark.
```

Quality check:

- Looks like a final article illustration sample, not a cover poster.
- Shows messy-to-clear transformation while staying simple.
- Both characters are on model and relationship is restrained.
