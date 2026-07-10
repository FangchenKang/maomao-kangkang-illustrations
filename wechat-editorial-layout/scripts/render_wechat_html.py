#!/usr/bin/env python3
"""Render Chinese long-form text as WeChat-friendly inline-style HTML."""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from html import escape
import json
from pathlib import Path
import re
from typing import Iterable


THEMES = ("renwu-editorial", "academic-editorial", "maomao-kangkang")
DENSITIES = ("compact", "balanced", "airy")
HEADING_STYLES = ("editorial", "numbered", "minimal")
BOOL_VALUES = {"true": True, "false": False}
THEME_CONFIG_RE = re.compile(
    r'<script\s+id="theme-config"\s+type="application/json">(.*?)</script>',
    re.DOTALL,
)
SENTENCE_RE = re.compile(r"[^。！？!?；;]+[。！？!?；;]?|[^。！？!?；;]+$")


@dataclass
class Block:
    kind: str
    text: str = ""
    level: int = 0
    origin: str = "source"
    label: str = ""


@dataclass
class Article:
    title: str
    subtitle: str = ""
    byline: list[str] = field(default_factory=list)
    blocks: list[Block] = field(default_factory=list)
    source_name: str = ""


def parse_bool(value: str) -> bool:
    lowered = value.strip().lower()
    if lowered not in BOOL_VALUES:
        raise argparse.ArgumentTypeError("expected true or false")
    return BOOL_VALUES[lowered]


def normalize_text(text: str) -> str:
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def normalize_inline_spacing(text: str) -> str:
    text = re.sub(r"[ \t]+", " ", text.strip())
    text = re.sub(r"\s+([，。！？；：、])", r"\1", text)
    text = re.sub(r"([（【《“‘])\s+", r"\1", text)
    text = re.sub(r"\s+([）】》”’])", r"\1", text)
    return text


def is_title_candidate(text: str) -> bool:
    plain = re.sub(r"^[#\s]+", "", text).strip()
    if not (2 <= len(plain) <= 60):
        return False
    if re.search(r"[。！？!?；;]$", plain):
        return False
    return not re.match(r"^(作者|来源|副标题|原标题|日期|时间)\s*[:：]", plain)


def is_plain_heading(text: str) -> bool:
    if not (2 <= len(text) <= 24):
        return False
    if re.search(r"[。！？!?；;，,：:]", text):
        return False
    patterns = (
        r"^[一二三四五六七八九十]+[、.]",
        r"^\d{1,2}[、.．]",
        r"^(导语|引言|序言|结语|尾声|参考资料|参考文献|作者简介)$",
        r"^(研究问题|研究发现|研究方法|案例|机制|讨论|结论|进入现场|回到现场)$",
    )
    return any(re.match(pattern, text) for pattern in patterns)


def is_quote_paragraph(text: str) -> bool:
    stripped = text.strip()
    return (
        len(stripped) <= 180
        and ((stripped.startswith("“") and stripped.endswith("”")) or
             (stripped.startswith('"') and stripped.endswith('"')))
    )


def parse_source(text: str, source_name: str = "") -> Article:
    lines = normalize_text(text).split("\n")
    blocks: list[Block] = []
    byline: list[str] = []
    title = ""
    subtitle = ""
    paragraph_lines: list[str] = []
    pending_origin = "source"
    footer_mode = False

    def flush_paragraph() -> None:
        nonlocal paragraph_lines, pending_origin, footer_mode, title
        if not paragraph_lines:
            return
        joined = "".join(line.strip() for line in paragraph_lines).strip()
        line_count = len(paragraph_lines)
        paragraph_lines = []
        if not joined:
            return

        if not title and line_count == 1 and is_title_candidate(joined):
            title = joined
        elif line_count == 1 and is_plain_heading(joined):
            heading_text = re.sub(r"^[一二三四五六七八九十\d]+[、.．]\s*", "", joined)
            blocks.append(Block("h2", heading_text, level=2, origin=pending_origin))
            footer_mode = heading_text in {"参考资料", "参考文献", "作者简介"}
        elif re.match(r"^(注|说明|提示|方法提示|补充说明)\s*[:：]", joined):
            blocks.append(Block("note", joined, origin=pending_origin))
        elif is_quote_paragraph(joined):
            blocks.append(Block("quote", joined, origin=pending_origin, label="人物原话"))
        else:
            kind = "footer" if footer_mode else "paragraph"
            blocks.append(Block(kind, joined, origin=pending_origin))
        pending_origin = "source"

    for raw_line in lines:
        stripped = raw_line.strip()
        if not stripped:
            flush_paragraph()
            continue

        marker = re.fullmatch(r"<!--\s*(EDITOR_[A-Z_]+).*?-->", stripped)
        if marker:
            flush_paragraph()
            pending_origin = marker.group(1).lower()
            continue

        heading = re.match(r"^(#{1,3})\s+(.+?)\s*$", stripped)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            heading_text = heading.group(2).strip()
            if level == 1 and not title:
                title = heading_text
            else:
                blocks.append(Block(f"h{level}", heading_text, level=level, origin=pending_origin))
                footer_mode = heading_text in {"参考资料", "参考文献", "作者简介"}
            pending_origin = "source"
            continue

        if re.fullmatch(r"[-—*_]{3,}", stripped):
            flush_paragraph()
            blocks.append(Block("separator"))
            continue

        meta = re.match(r"^(副标题|原标题|作者|来源|日期|时间)\s*[:：]\s*(.+)$", stripped)
        if meta:
            flush_paragraph()
            key, value = meta.groups()
            if key in {"副标题", "原标题"} and not subtitle:
                subtitle = value.strip()
            else:
                byline.append(f"{key}：{value.strip()}")
            continue

        quote = re.match(r"^>\s*(.+)$", stripped)
        if quote:
            flush_paragraph()
            quote_text = quote.group(1).strip()
            if quote_text.startswith("原文摘引："):
                blocks.append(Block("pullquote", quote_text[5:].strip(), origin=pending_origin, label="原文摘引"))
            elif quote_text.startswith("编辑提炼："):
                blocks.append(Block("pullquote", quote_text[5:].strip(), origin="editor_rephrased", label="编辑提炼"))
            else:
                blocks.append(Block("quote", quote_text, origin=pending_origin, label="引语"))
            pending_origin = "source"
            continue

        list_item = re.match(r"^(?:[-*+]\s+|\d+[.)、]\s*)(.+)$", stripped)
        if list_item:
            flush_paragraph()
            blocks.append(Block("list_item", list_item.group(1).strip(), origin=pending_origin))
            pending_origin = "source"
            continue

        paragraph_lines.append(stripped)

    flush_paragraph()

    if not title:
        title = Path(source_name).stem if source_name else "未命名文章"

    for block in blocks:
        if block.kind == "paragraph":
            block.kind = "lead"
            break

    return Article(title=title, subtitle=subtitle, byline=byline, blocks=blocks, source_name=source_name)


def split_sentences(text: str) -> list[str]:
    return [match.group(0).strip() for match in SENTENCE_RE.finditer(text) if match.group(0).strip()]


def split_long_paragraph(text: str, target: int = 150, maximum: int = 220) -> list[str]:
    if len(text) <= maximum:
        return [text]
    sentences = split_sentences(text)
    if len(sentences) <= 1:
        return [text]
    chunks: list[str] = []
    current = ""
    for sentence in sentences:
        if current and len(current) + len(sentence) > target:
            chunks.append(current)
            current = sentence
        else:
            current += sentence
    if current:
        chunks.append(current)
    return chunks


def polish_blocks(blocks: Iterable[Block], mode: str, preserve_wording: bool) -> list[Block]:
    polished: list[Block] = []
    for block in blocks:
        text = block.text
        if mode == "light":
            text = normalize_inline_spacing(text)
        if block.kind in {"paragraph", "lead"} and mode == "light":
            pieces = split_long_paragraph(text)
            for index, piece in enumerate(pieces):
                kind = block.kind if index == 0 else "paragraph"
                polished.append(Block(kind, piece, block.level, block.origin, block.label))
        else:
            polished.append(Block(block.kind, text, block.level, block.origin, block.label))

    # Even when preserve_wording is false, the renderer remains conservative.
    # Semantic rewriting belongs in the agent review step, where it can be disclosed.
    _ = preserve_wording
    return polished


def derive_heading(paragraph: str, ordinal: int) -> str:
    rules = (
        (("从现场到文章", "结构转换", "重新组织为问题"), "从材料走向解释"),
        (("田野", "现场", "村庄", "社区"), "进入现场"),
        (("记录", "访谈", "材料", "笔记"), "材料如何被留下"),
        (("分析", "机制", "解释", "概念"), "从材料走向解释"),
        (("方法", "研究设计", "抽样"), "方法不只是步骤"),
        (("但是", "然而", "问题", "困难"), "被忽略的转折"),
        (("因此", "最后", "真正", "这意味着"), "回到最初的问题"),
    )
    for keywords, heading in rules:
        if any(keyword in paragraph for keyword in keywords):
            return heading
    defaults = ("从问题开始", "看见材料之间的关系", "形成可以讨论的解释")
    return defaults[min(ordinal, len(defaults) - 1)]


def infer_headings(blocks: list[Block]) -> list[Block]:
    footer_headings = {"参考资料", "参考文献", "作者简介"}
    if any(block.kind == "h2" and block.text not in footer_headings for block in blocks):
        return blocks
    paragraph_positions = [
        index for index, block in enumerate(blocks) if block.kind in {"paragraph", "lead"}
    ]
    if len(paragraph_positions) < 6:
        return blocks

    targets = []
    for fraction in (0.18, 0.5, 0.8):
        position = paragraph_positions[min(round((len(paragraph_positions) - 1) * fraction), len(paragraph_positions) - 1)]
        if position > 0 and position not in targets:
            targets.append(position)

    result: list[Block] = []
    target_set = set(targets)
    heading_ordinal = 0
    for index, block in enumerate(blocks):
        if index in target_set:
            result.append(
                Block(
                    "h2",
                    derive_heading(block.text, heading_ordinal),
                    level=2,
                    origin="editor_added_heading",
                )
            )
            heading_ordinal += 1
        result.append(block)
    return result


def score_quote(sentence: str) -> int:
    if not (28 <= len(sentence) <= 100):
        return -1
    score = 0
    for marker in ("不是", "而是", "真正", "重要", "这意味着", "因此", "不能", "只有"):
        if marker in sentence:
            score += 2
    if "，" in sentence:
        score += 1
    if re.search(r"[：；]", sentence):
        score -= 1
    return score


def add_auto_pull_quotes(blocks: list[Block], enabled: bool) -> list[Block]:
    if not enabled or any(block.kind == "pullquote" for block in blocks):
        return blocks

    candidates: list[tuple[int, int, str]] = []
    for block_index, block in enumerate(blocks):
        if block.kind not in {"paragraph", "lead"}:
            continue
        for sentence in split_sentences(block.text):
            score = score_quote(sentence)
            if score >= 3:
                candidates.append((score, block_index, sentence))

    selected: dict[int, str] = {}
    for _, block_index, sentence in sorted(candidates, reverse=True):
        if block_index not in selected:
            selected[block_index] = sentence
        if len(selected) == 2:
            break

    result: list[Block] = []
    for index, block in enumerate(blocks):
        result.append(block)
        if index in selected:
            result.append(
                Block(
                    "pullquote",
                    selected[index],
                    origin="editor_extracted_pull_quote",
                    label="原文摘引",
                )
            )
    return result


def prepare_article(
    text: str,
    source_name: str,
    paragraph_polish: str,
    preserve_wording: bool,
    pull_quotes: str,
) -> Article:
    article = parse_source(text, source_name)
    article.blocks = polish_blocks(article.blocks, paragraph_polish, preserve_wording)
    article.blocks = infer_headings(article.blocks)
    article.blocks = add_auto_pull_quotes(article.blocks, pull_quotes == "auto")
    return article


def heading_text(text: str, style: str, h2_index: int, h3_index: int) -> str:
    if style == "numbered":
        if h3_index:
            return f"{h2_index}.{h3_index} {text}"
        return f"{h2_index:02d} {text}"
    return text


def article_to_markdown(article: Article, theme: str, heading_style: str) -> str:
    lines = [
        f"<!-- theme: {theme}; heading_style: {heading_style} -->",
        f"# {article.title}",
    ]
    if article.subtitle:
        lines.extend(["", f"副标题：{article.subtitle}"])
    if article.byline:
        lines.extend(["", "  ".join(article.byline)])

    h2_index = 0
    h3_index = 0
    for block in article.blocks:
        lines.append("")
        if block.origin == "editor_added_heading":
            lines.append("<!-- EDITOR_ADDED_HEADING -->")
        elif block.origin == "editor_extracted_pull_quote":
            lines.append("<!-- EDITOR_EXTRACTED_PULL_QUOTE -->")
        elif block.origin == "editor_rephrased":
            lines.append("<!-- EDITOR_REPHRASED -->")

        if block.kind == "h2":
            h2_index += 1
            h3_index = 0
            lines.append(f"## {heading_text(block.text, heading_style, h2_index, 0)}")
        elif block.kind == "h3":
            h3_index += 1
            lines.append(f"### {heading_text(block.text, heading_style, h2_index, h3_index)}")
        elif block.kind == "quote":
            prefix = f"{block.label}：" if block.label else ""
            lines.append(f"> {prefix}{block.text}")
        elif block.kind == "pullquote":
            label = block.label or "原文摘引"
            lines.append(f"> {label}：{block.text}")
        elif block.kind == "note":
            lines.append(f"> {block.text}")
        elif block.kind == "separator":
            lines.append("---")
        elif block.kind == "list_item":
            lines.append(f"- {block.text}")
        else:
            lines.append(block.text)
    return "\n".join(lines).strip() + "\n"


def parse_style(style: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for declaration in style.split(";"):
        if ":" not in declaration:
            continue
        key, value = declaration.split(":", 1)
        parsed[key.strip()] = value.strip()
    return parsed


def style_string(style: dict[str, str]) -> str:
    return ";".join(f"{key}:{value}" for key, value in style.items()) + ";"


def update_style(style: str, **updates: str) -> str:
    parsed = parse_style(style)
    parsed.update({key.replace("_", "-"): value for key, value in updates.items()})
    return style_string(parsed)


def apply_density(config: dict[str, str], density: str) -> dict[str, str]:
    adjusted = dict(config)
    if density == "compact":
        adjusted["article_style"] = update_style(adjusted["article_style"], padding="30px 20px 44px")
        adjusted["paragraph_style"] = update_style(adjusted["paragraph_style"], margin="0 0 15px", line_height="1.78")
        adjusted["h2_style"] = update_style(adjusted["h2_style"], margin="36px 0 16px")
    elif density == "balanced":
        adjusted["article_style"] = update_style(adjusted["article_style"], padding="36px 22px 54px")
        adjusted["paragraph_style"] = update_style(adjusted["paragraph_style"], margin="0 0 20px", line_height="1.88")
        adjusted["h2_style"] = update_style(adjusted["h2_style"], margin="42px 0 19px")
    return adjusted


def load_theme(theme: str, themes_dir: Path) -> tuple[str, dict[str, str]]:
    path = themes_dir / f"{theme}.html"
    raw = path.read_text(encoding="utf-8")
    match = THEME_CONFIG_RE.search(raw)
    if not match:
        raise ValueError(f"theme config missing in {path}")
    config = json.loads(match.group(1))
    template = THEME_CONFIG_RE.sub("", raw)
    return template, config


def render_inline(text: str, config: dict[str, str]) -> str:
    rendered = escape(text, quote=False)
    rendered = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        lambda match: f'<a href="{escape(match.group(2), quote=True)}" style="{config["link_style"]}">{match.group(1)}</a>',
        rendered,
    )
    rendered = re.sub(
        r"\*\*(.+?)\*\*",
        lambda match: f'<strong style="{config["strong_style"]}">{match.group(1)}</strong>',
        rendered,
    )
    rendered = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", rendered)
    rendered = rendered.replace("\n", "<br>")
    return rendered


def render_article_content(article: Article, config: dict[str, str], heading_style: str) -> str:
    parts: list[str] = []
    parts.append(
        f'    <h1 style="{config["title_style"]}">{render_inline(article.title, config)}</h1>'
    )
    if article.subtitle:
        parts.append(
            f'    <p data-editorial-role="subtitle" style="{config["subtitle_style"]}">{render_inline(article.subtitle, config)}</p>'
        )
    if article.byline:
        parts.append(
            f'    <p data-editorial-role="byline" style="{config["byline_style"]}">{render_inline(" · ".join(article.byline), config)}</p>'
        )

    h2_index = 0
    h3_index = 0
    for block in article.blocks:
        origin_attr = escape(block.origin, quote=True)
        content = render_inline(block.text, config)
        if block.kind == "h2":
            h2_index += 1
            h3_index = 0
            title = render_inline(heading_text(block.text, heading_style, h2_index, 0), config)
            parts.append(f'    <h2 data-editorial-origin="{origin_attr}" style="{config["h2_style"]}">{title}</h2>')
        elif block.kind == "h3":
            h3_index += 1
            title = render_inline(heading_text(block.text, heading_style, h2_index, h3_index), config)
            parts.append(f'    <h3 data-editorial-origin="{origin_attr}" style="{config["h3_style"]}">{title}</h3>')
        elif block.kind == "lead":
            parts.append(f'    <p data-editorial-role="lead" style="{config["lead_style"]}">{content}</p>')
        elif block.kind == "paragraph":
            parts.append(f'    <p style="{config["paragraph_style"]}">{content}</p>')
        elif block.kind == "quote":
            label = f'<span style="{config["label_style"]}">{escape(block.label)}</span><br>' if block.label else ""
            parts.append(f'    <blockquote data-editorial-origin="{origin_attr}" style="{config["quote_style"]}">{label}{content}</blockquote>')
        elif block.kind == "pullquote":
            label = block.label or "原文摘引"
            parts.append(
                f'    <blockquote data-editorial-origin="{origin_attr}" data-editorial-role="pull-quote" style="{config["pull_quote_style"]}">'
                f'<span style="{config["label_style"]}">{escape(label)}</span><br>{content}</blockquote>'
            )
        elif block.kind == "note":
            label = "方法提示" if config["name"] == "academic-editorial" else "补充说明"
            parts.append(
                f'    <aside style="{config["note_style"]}"><span style="{config["label_style"]}">{label}</span><br>{content}</aside>'
            )
        elif block.kind == "separator":
            parts.append(f'    <hr style="{config["separator_style"]}">')
        elif block.kind == "list_item":
            parts.append(f'    <p style="{config["paragraph_style"]}"><span style="color:{config["accent"]};font-weight:700;">•</span>&nbsp; {content}</p>')
        elif block.kind == "footer":
            parts.append(f'    <p data-editorial-role="footer" style="{config["footer_style"]}">{content}</p>')
    return "\n".join(parts)


def article_to_html(
    article: Article,
    theme: str,
    density: str,
    heading_style: str,
    themes_dir: Path,
) -> str:
    template, raw_config = load_theme(theme, themes_dir)
    config = apply_density(raw_config, density)
    content = render_article_content(article, config, heading_style)
    return (
        template.replace("{{DOCUMENT_TITLE}}", escape(article.title))
        .replace("{{BODY_STYLE}}", config["body_style"])
        .replace("{{ARTICLE_STYLE}}", config["article_style"])
        .replace("{{ARTICLE_CONTENT}}", content)
    )


def preview_wrapper(article_file: str, title: str) -> str:
    safe_file = escape(article_file, quote=True)
    safe_title = escape(title)
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{safe_title} · 移动端预览</title>
</head>
<body style="margin:0;padding:28px;background:#E9ECEF;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;color:#263238;">
  <main style="max-width:980px;margin:0 auto;">
    <p style="margin:0 0 16px;font-size:14px;line-height:1.7;color:#52616A;">移动端阅读框：390 × 844 px。文章源文件：<a href="{safe_file}" style="color:#3E6F8E;">{safe_file}</a></p>
    <iframe title="{safe_title}" src="{safe_file}" style="display:block;width:390px;max-width:100%;height:844px;margin:0 auto;border:1px solid #C8CDD1;background:#FFFFFF;box-shadow:0 8px 28px rgba(35,45,50,.12);"></iframe>
  </main>
</body>
</html>
"""


def build_outputs(
    input_path: Path,
    output_dir: Path,
    theme: str,
    density: str,
    heading_style: str,
    pull_quotes: str,
    paragraph_polish: str,
    output_format: str,
    preserve_wording: bool,
    preview: bool,
    stem: str | None = None,
    markdown_name: str | None = None,
    html_name: str | None = None,
) -> dict[str, str]:
    source_text = input_path.read_text(encoding="utf-8")
    article = prepare_article(
        source_text,
        input_path.name,
        paragraph_polish,
        preserve_wording,
        pull_quotes,
    )
    script_dir = Path(__file__).resolve().parent
    themes_dir = script_dir.parent / "themes"
    output_dir.mkdir(parents=True, exist_ok=True)
    base = stem or input_path.stem
    paths: dict[str, str] = {}

    if output_format in {"markdown", "both"}:
        md_path = output_dir / (markdown_name or f"{base}-structured.md")
        md_path.write_text(article_to_markdown(article, theme, heading_style), encoding="utf-8")
        paths["markdown"] = str(md_path.resolve())

    if output_format in {"html", "both"}:
        html_path = output_dir / (html_name or f"{base}-wechat.html")
        html_text = article_to_html(article, theme, density, heading_style, themes_dir)
        html_path.write_text(html_text, encoding="utf-8")
        paths["html"] = str(html_path.resolve())
        if preview:
            preview_path = output_dir / f"{base}-preview.html"
            preview_path.write_text(preview_wrapper(html_path.name, article.title), encoding="utf-8")
            paths["preview"] = str(preview_path.resolve())

    paths["title"] = article.title
    paths["theme"] = theme
    return paths


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 Markdown or plain-text article")
    parser.add_argument("--theme", choices=THEMES, default="renwu-editorial")
    parser.add_argument("--layout-density", choices=DENSITIES, default="airy")
    parser.add_argument("--heading-style", choices=HEADING_STYLES, default="editorial")
    parser.add_argument("--pull-quotes", choices=("auto", "off"), default="auto")
    parser.add_argument("--paragraph-polish", choices=("none", "light"), default="light")
    parser.add_argument("--output-format", choices=("markdown", "html", "both"), default="both")
    parser.add_argument("--preserve-wording", type=parse_bool, default=True)
    parser.add_argument("--preview", type=parse_bool, default=True)
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--stem")
    parser.add_argument("--markdown-name")
    parser.add_argument("--html-name")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    paths = build_outputs(
        input_path=args.input,
        output_dir=args.output_dir,
        theme=args.theme,
        density=args.layout_density,
        heading_style=args.heading_style,
        pull_quotes=args.pull_quotes,
        paragraph_polish=args.paragraph_polish,
        output_format=args.output_format,
        preserve_wording=args.preserve_wording,
        preview=args.preview,
        stem=args.stem,
        markdown_name=args.markdown_name,
        html_name=args.html_name,
    )
    print(json.dumps(paths, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
