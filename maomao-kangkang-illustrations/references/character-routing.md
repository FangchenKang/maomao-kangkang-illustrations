# Character Routing

Use this file whenever a user specifies `character=...`, asks for a specific role, or provides article content that needs automatic character selection.

Character routing is independent from output routing. Before selecting a character, apply this hard default: unless the user explicitly requests a high-information viewpoint image, teaching poster, structural explainer, knowledge diagram, infographic, or more on-image text, prefer low-text action, `comic`, or `analogy_comic` expression. Academic subject matter does not by itself trigger `detailed`.

## Output Routing Before Character Selection

- Requests for a cover, body illustration, comic feel, everyday analogy, lighter treatment, Q version, panels, dialogue, easier explanation, or less text: prefer a single-scene action metaphor, `comic`, or `analogy_comic`.
- Requests explicitly asking to explain a mechanism/structure, a knowledge diagram, viewpoint diagram, teaching-poster explainer, infographic, or high information density: prefer `detailed`.
- Cover default: `text_density=low`, `dialogue_preferred=false`, `cover_text_budget=minimal`; never auto-fill the cover with small explanatory copy.
- Body comic default: `text_density=low_to_medium`, `dialogue_preferred=true`, `panel_count=4`; use 6 when the story needs setup and a comprehension beat.
- Record `explicit_high_density_request`, `mode_selection_reason`, and `low_text_strategy_reason` in the shot list.

## Supported Modes

- `character=maomao`: Use Maomao only.
- `character=kangkang`: Use Kangkang only.
- `character=couple` or `character=maomao_kangkang`: Use Maomao and Kangkang together as a restrained everyday couple.
- `character=daji`: Use Daji, the academic mentor, only.
- `character=mentor_with_kangkang`: Use Daji and Kangkang as mentor and student; this is a group scene, not a romantic mode.
- `character=auto`: Select Maomao, Kangkang, couple, Daji, or the mentor-student group from the content. This is the default.

## Auto Selection

Choose `maomao` when the content leans toward nature, everyday life, reading, fields, healing, soft expression, light academic notes, literary observation, diaries, travel notes, or gentle personal reflection.

Choose `kangkang` when the content leans toward knowledge explanation, methodology, classrooms, academic presentations, public issues, research workflows, rational expression, structured thinking, reports, or lectures.

Choose `couple` when the content leans toward companionship, mutual growth, couple interaction, shared learning, shared research, reading together, recording life together, gentle daily support, or facing a problem together.

Choose `daji` when the content centers on mentor guidance, thesis revision, paper feedback, research-method training, classroom explanation, academic growth, preparation for a defense, or encouraging a student. Methodology remains `kangkang` when the researcher is independently analyzing a problem; it becomes `daji` when a mentor is explicitly explaining, correcting, coaching, or evaluating.

Choose `mentor_with_kangkang` when Daji actively guides Kangkang: annotating a draft while Kangkang records revisions, answering a question, calibrating a research design together, or reviewing progress. Never use this mode for companionship or couple interaction.

If multiple signals appear, choose the character mode that carries the core emotional and cognitive action of the illustration. Do not use couple mode merely because both characters exist; use it when the relationship or shared action is meaningful.

## Shot List Fields

For every proposed illustration, include:

- `character_mode`: `maomao`, `kangkang`, `couple`, `daji`, `mentor_with_kangkang`, or `auto`.
- `selected_character`: `毛毛`, `康康`, `毛毛 & 康康`, `大吉`, or `大吉 & 康康`.
- `palette_source`: Maomao palette, Kangkang palette, couple joint palette, Daji palette, or mentor-student joint palette.
- `relationship_mode`: `single`, `couple_support`, `shared_learning`, `shared_research`, `shared_life_record`, `mentor_guidance`, or `none`.
- `explicit_high_density_request`: whether the user explicitly authorized a high-text/high-density layout.
- `mode_selection_reason`: why `comic`, `analogy_comic`, or `detailed` was selected.
- `low_text_strategy_reason`: how action, dialogue, props, or panels carry the viewpoint when high density was not requested.

## Couple Rules

`couple` is a relationship mode, not a third person. Both Maomao and Kangkang must appear with their own fixed visual identities.

Show warm, natural, restrained companionship: reading together, taking notes together, discussing, walking, researching, looking at scenery, attending academic events, or organizing materials on a computer.

Avoid idol-drama poses, excessive intimacy, dramatic love-comic expressions, high-saturation neon colors, and any legacy black-monster style.

## Daji and Mentor-Student Rules

Daji defaults to `character_render_mode=chibi`. Formal or academic subject matter does not switch him to normal; only an explicit user request does.

Keep the square glasses, very short neat hair, deep brown academy-style top, sturdy calm presence, and the small mole near the left eye/eyebrow area as shown by the references. His actions must explain, annotate, guide, encourage, calibrate, comment, or give feedback. Do not reduce him to a generic teacher standing beside a whiteboard.

In `mentor_with_kangkang`, Daji leads the guidance action and Kangkang records, thinks, asks, or revises. The image must read immediately as mentor and student, never as a couple.

Unless the user explicitly asks for a thesis-structure diagram or methods teaching poster, Daji scenes default to low text and visible interaction: red-pen annotations, Kangkang's question, a circled logical break, a revision arrow, and one next-step card. Do not route ordinary mentor feedback to a wall of labels or explanation cards.
