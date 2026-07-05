# 生图提示词模板

每张图单独生成。先读取 `characters/characters.json` 和 `references/character-routing.md`，解析 `character={maomao|kangkang|couple|maomao_kangkang|auto}`，再替换变量。不要把多张图拼在一起。

明确支持的角色参数：

- `character=maomao`
- `character=kangkang`
- `character=couple`
- `character=maomao_kangkang`
- `character=auto`

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Character mode:
character={maomao|kangkang|couple|maomao_kangkang|auto}
Resolved character: {selected_character}
Palette source: {maomao palette | kangkang palette | couple joint palette}
Relationship mode: {single | couple_support | shared_learning | shared_research | shared_life_record | none}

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

Theme:
{正文配图主题}

Structure type:
{结构类型：Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜 / 单人观察 / 双人协作}

Core idea:
{这张图要表达的核心意思}

Composition:
{具体画面：角色在哪里、正在做什么、主要物件是什么、信息如何流动、角色如何承担核心表达动作}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Chinese handwritten labels:
{标注词1} / {标注词2} / {标注词3} / {标注词4} / {可选标注词5}

Color use:
Use only the selected character palette. Maomao uses mint blue, sky blue, cream, dark brown, warm skin tone. Kangkang uses soft blue, shirt blue, pale grey, deep dark, white, warm skin tone. Couple mode uses the joint palette from both characters. Do not default to the old black-red-orange-blue annotation system.

Constraints:
One image explains only one core structure. Keep the main subject around 40%-65% of the canvas. Preserve enough blank or calm space. Use at most 5-8 short handwritten Chinese labels. Do not write a title in the top-left corner. Do not write the structure type on the image. Do not make it a formal diagram, course slide, dense explainer, brand KV, or idol-drama poster. Do not make Maomao or Kangkang lose their fixed outfit and identity. Do not use old Xiaohei as the main character unless the user explicitly asks for a legacy recreation.
```

## 图像编辑提示

去掉标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same clean background, matching the surrounding visual style. Preserve everything else exactly: characters, labels, paths, line style, composition, aspect ratio, and image quality. Do not add any new text or objects.
```

增强角色一致性：

```text
Regenerate this illustration with the same core meaning and simple layout, but make the selected character identity stronger. Keep Maomao's side braid or side ponytail, mint blue top, blue-white checkered long skirt, and white sneakers; keep Kangkang's short black hair, glasses, blue collared shirt, black long pants, and white sneakers. Use only the selected character palette and keep the mood fresh, clean, gentle, and lightly academic.
```

增强情侣同框：

```text
Regenerate this illustration with Maomao and Kangkang both present as a warm restrained couple. They should share the conceptual action, such as reading, discussing, taking notes, researching, walking, or organizing materials together. Keep the relationship gentle and natural, not overly sweet or dramatic.
```
