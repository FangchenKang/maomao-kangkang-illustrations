#!/usr/bin/env python3
"""Assemble a laid-out article with generated images or executable placeholders."""

from __future__ import annotations

import argparse
from collections import defaultdict
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
from typing import Any


HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*$")
NUMBER_PREFIX_RE = re.compile(r"^(?:\d+(?:\.\d+)*|[一二三四五六七八九十]+)[、.．\s]+")


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def normalize_heading(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("**", "").strip()
    return NUMBER_PREFIX_RE.sub("", text).strip()


def clean_cell(value: Any) -> str:
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


def image_number(task: dict[str, Any]) -> str:
    match = re.search(r"(\d+)", str(task.get("image_id", "")))
    return f"{int(match.group(1)):02d}" if match else "--"


def ensure_image(task: dict[str, Any], output_dir: Path) -> tuple[bool, str, str]:
    status = str(task.get("generation_status", "planned"))
    file_name = str(task.get("file_name", "")).strip()
    generated_path = str(task.get("generated_path", "")).strip()
    if status not in {"generated", "approved"}:
        return False, file_name, status
    if not file_name or not generated_path:
        return False, file_name, "placeholder_missing_generated_path"

    source = Path(generated_path).expanduser()
    if not source.is_absolute():
        source = output_dir / source
    if not source.exists():
        return False, file_name, "placeholder_missing_generated_file"

    images_dir = output_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    destination = images_dir / file_name
    if source.resolve() != destination.resolve():
        shutil.copy2(source, destination)
    return True, file_name, "generated"


def markdown_block(task: dict[str, Any], generated: bool, effective_status: str) -> str:
    image_id = str(task["image_id"])
    caption = str(task.get("caption", "")).strip()
    render_mode = str(task.get("image_character_render_mode", "chibi"))
    character = str(task.get("selected_character", "auto"))
    output_mode = str(task.get("selected_output_mode", "auto"))
    file_name = str(task.get("file_name", "")).strip()
    number = image_number(task)

    if generated:
        return (
            f"<!-- ILLUSTRATION image_id={image_id} render_mode={render_mode} -->\n"
            f"![{caption}](images/{file_name})\n\n"
            f"*{caption}*"
        )
    return (
        f"<!-- ILLUSTRATION_PLACEHOLDER image_id={image_id} character={character} "
        f"character_render_mode={render_mode} output_mode={output_mode} status={effective_status} -->\n"
        f"> **配图占位 {number}**：{caption}。生成参数已保存在 illustration-plan.json。"
    )


def html_block(task: dict[str, Any], generated: bool, effective_status: str) -> str:
    image_id = escape(str(task["image_id"]), quote=True)
    caption = escape(str(task.get("caption", "")).strip())
    render_mode = escape(str(task.get("image_character_render_mode", "chibi")), quote=True)
    character = escape(str(task.get("selected_character", "auto")), quote=True)
    output_mode = escape(str(task.get("selected_output_mode", "auto")), quote=True)
    file_name = escape(str(task.get("file_name", "")).strip(), quote=True)
    number = image_number(task)
    figure_style = "margin:32px 0;padding:0;"
    caption_style = "margin:10px 0 0;color:#6F7A80;font-size:13px;line-height:1.7;text-align:center;"

    if generated:
        return (
            f'\n    <figure data-image-id="{image_id}" data-render-mode="{render_mode}" '
            f'data-generation-status="generated" style="{figure_style}">\n'
            f'      <img src="images/{file_name}" alt="{caption}" '
            'style="display:block;width:100%;max-width:100%;height:auto;margin:0;border-radius:6px;">\n'
            f'      <figcaption style="{caption_style}">{caption}</figcaption>\n'
            "    </figure>"
        )

    placeholder_style = (
        "box-sizing:border-box;width:100%;min-height:160px;padding:24px;"
        "border:1px dashed #AAB6BC;background:#F7F9FA;color:#52646E;"
        "font-size:14px;line-height:1.8;text-align:center;"
    )
    return (
        f'\n    <figure data-image-id="{image_id}" data-render-mode="{render_mode}" '
        f'data-character="{character}" data-output-mode="{output_mode}" '
        f'data-generation-status="placeholder" data-placeholder-reason="{escape(effective_status, quote=True)}" '
        f'style="{figure_style}">\n'
        f'      <div style="{placeholder_style}"><strong style="font-weight:700;">配图占位 {number}</strong><br>'
        "Q 版任务参数已保存，可在图像工具可用时继续生成。</div>\n"
        f'      <figcaption style="{caption_style}">{caption}</figcaption>\n'
        "    </figure>"
    )


class HTMLIllustrationInserter(HTMLParser):
    def __init__(self, blocks_by_heading: dict[str, list[str]]) -> None:
        super().__init__(convert_charrefs=False)
        self.blocks_by_heading = blocks_by_heading
        self.output: list[str] = []
        self.in_article = False
        self.article_section_depth = 0
        self.heading_tag: str | None = None
        self.heading_text: list[str] = []
        self.inserted_headings: set[str] = set()

    def handle_decl(self, decl: str) -> None:
        self.output.append(f"<!{decl}>")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        raw = self.get_starttag_text()
        self.output.append(raw)
        attr_map = dict(attrs)
        if tag == "section" and attr_map.get("data-wechat-article") == "true" and not self.in_article:
            self.in_article = True
            self.article_section_depth = 1
        elif self.in_article and tag == "section":
            self.article_section_depth += 1
        if self.in_article and tag in {"h2", "h3"} and self.heading_tag is None:
            self.heading_tag = tag
            self.heading_text = []

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.output.append(self.get_starttag_text())

    def handle_endtag(self, tag: str) -> None:
        self.output.append(f"</{tag}>")
        if self.heading_tag == tag:
            normalized = normalize_heading("".join(self.heading_text))
            blocks = self.blocks_by_heading.get(normalized, [])
            if blocks:
                self.output.extend(blocks)
                self.inserted_headings.add(normalized)
            self.heading_tag = None
            self.heading_text = []
        if self.in_article and tag == "section":
            self.article_section_depth -= 1
            if self.article_section_depth == 0:
                self.in_article = False

    def handle_data(self, data: str) -> None:
        self.output.append(data)
        if self.heading_tag is not None:
            self.heading_text.append(data)

    def handle_entityref(self, name: str) -> None:
        token = f"&{name};"
        self.output.append(token)
        if self.heading_tag is not None:
            self.heading_text.append(token)

    def handle_charref(self, name: str) -> None:
        token = f"&#{name};"
        self.output.append(token)
        if self.heading_tag is not None:
            self.heading_text.append(token)

    def handle_comment(self, data: str) -> None:
        self.output.append(f"<!--{data}-->")

    def handle_pi(self, data: str) -> None:
        self.output.append(f"<?{data}>")

    def result(self) -> str:
        return "".join(self.output)


def collect_markdown_headings(markdown: str) -> set[str]:
    headings: set[str] = set()
    for line in markdown.splitlines():
        match = HEADING_RE.match(line)
        if match:
            headings.add(normalize_heading(match.group(2)))
    return headings


def insert_markdown(markdown: str, blocks_by_heading: dict[str, list[str]]) -> str:
    lines: list[str] = []
    inserted: set[str] = set()
    for line in markdown.splitlines():
        lines.append(line)
        match = HEADING_RE.match(line)
        if not match:
            continue
        heading = normalize_heading(match.group(2))
        blocks = blocks_by_heading.get(heading, [])
        if blocks:
            for block in blocks:
                lines.extend(["", block])
            inserted.add(heading)
    missing = set(blocks_by_heading) - inserted
    if missing:
        raise ValueError(f"Markdown insertion headings not found: {sorted(missing)}")
    return "\n".join(lines).rstrip() + "\n"


def image_manifest(tasks: list[dict[str, Any]], effective: dict[str, tuple[bool, str]]) -> str:
    if not tasks:
        return "# 图片清单\n\n本次没有配图任务，文字版本可独立交付。\n"
    lines = [
        "# 图片清单",
        "",
        "| 图片 | 文件名 | 对应章节 | 说明 | 类型 | 角色 | Render mode | Q版 | 生成状态 | QA |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for task in tasks:
        generated, status = effective[str(task["image_id"])]
        render_mode = str(task.get("image_character_render_mode", ""))
        qa_status = str(task.get("qa_status", "pending"))
        if not generated and qa_status == "pending":
            qa_status = "fallback documented"
        lines.append(
            "| {image_id} | {file_name} | {heading} | {caption} | {mode} | {character} | "
            "{render} | {is_chibi} | {status} | {qa} |".format(
                image_id=clean_cell(task.get("image_id")),
                file_name=clean_cell(task.get("file_name")),
                heading=clean_cell(task.get("insertion_after_heading")),
                caption=clean_cell(task.get("caption")),
                mode=clean_cell(task.get("selected_output_mode")),
                character=clean_cell(task.get("selected_character")),
                render=clean_cell(render_mode),
                is_chibi="是" if render_mode == "chibi" else "否",
                status=clean_cell(status),
                qa=clean_cell(qa_status),
            )
        )
    lines.extend(
        [
            "",
            "本地占位图不会自动上传到微信公众号。生成真实图片后，按文件名放入 `images/` 并重新运行合并脚本。",
            "",
        ]
    )
    return "\n".join(lines)


def assemble(args: argparse.Namespace) -> dict[str, Any]:
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "images").mkdir(exist_ok=True)

    markdown = args.layout_md.read_text(encoding="utf-8")
    html = args.layout_html.read_text(encoding="utf-8")
    plan = load_json(args.plan)
    tasks = list(plan.get("images", []))

    md_blocks: dict[str, list[str]] = defaultdict(list)
    html_blocks: dict[str, list[str]] = defaultdict(list)
    effective: dict[str, tuple[bool, str]] = {}

    available_headings = collect_markdown_headings(markdown)
    required_headings = {normalize_heading(str(task.get("insertion_after_heading", ""))) for task in tasks}
    missing = required_headings - available_headings
    if missing:
        raise ValueError(f"Plan headings not found in layout Markdown: {sorted(missing)}")

    for task in tasks:
        image_id = str(task.get("image_id", "")).strip()
        if not image_id:
            raise ValueError("each image task requires image_id")
        heading = normalize_heading(str(task.get("insertion_after_heading", "")))
        generated, file_name, status = ensure_image(task, output_dir)
        if generated:
            task["generation_status"] = "generated"
            task["generated_path"] = f"images/{file_name}"
        else:
            if str(task.get("generated_path", "")).strip():
                task["failure_reason"] = (
                    str(task.get("failure_reason", "")).strip()
                    or f"Generated source was unavailable during assembly: {status}"
                )
            task["generation_status"] = "placeholder"
            task["generated_path"] = ""
        effective[image_id] = (generated, status)
        md_blocks[heading].append(markdown_block(task, generated, status))
        html_blocks[heading].append(html_block(task, generated, status))

    final_markdown = insert_markdown(markdown, md_blocks)
    html_inserter = HTMLIllustrationInserter(html_blocks)
    html_inserter.feed(html)
    html_missing = set(html_blocks) - html_inserter.inserted_headings
    if html_missing:
        raise ValueError(f"Plan headings not found in layout HTML: {sorted(html_missing)}")

    final_md_path = output_dir / "final-article.md"
    final_html_path = output_dir / "final-wechat.html"
    image_manifest_path = output_dir / "image-manifest.md"
    final_md_path.write_text(final_markdown, encoding="utf-8")
    final_html_path.write_text(html_inserter.result(), encoding="utf-8")
    image_manifest_path.write_text(image_manifest(tasks, effective), encoding="utf-8")
    write_json(output_dir / "illustration-plan.json", plan)

    if args.manifest:
        manifest = load_json(args.manifest)
        workflow = manifest.setdefault("workflow", {})
        workflow["assembly_status"] = "complete"
        if not tasks:
            requested = manifest.get("parameters", {}).get("illustrations")
            workflow["illustration_generation_status"] = "off" if requested == "off" else "not_required"
        else:
            workflow["illustration_generation_status"] = (
                "complete" if all(generated for generated, _ in effective.values()) else "placeholder_fallback"
            )
        manifest["image_count"] = len(tasks)
        write_json(args.manifest, manifest)

    return {
        "final_markdown": str(final_md_path),
        "final_html": str(final_html_path),
        "image_manifest": str(image_manifest_path),
        "image_count": len(tasks),
        "generated_count": sum(1 for generated, _ in effective.values() if generated),
        "placeholder_count": sum(1 for generated, _ in effective.values() if not generated),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout-md", type=Path, required=True)
    parser.add_argument("--layout-html", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--manifest", type=Path)
    return parser


def main() -> int:
    result = assemble(build_parser().parse_args())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
