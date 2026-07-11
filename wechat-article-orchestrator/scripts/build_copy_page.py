#!/usr/bin/env python3
"""Build a self-contained page that copies only the final WeChat article body."""

from __future__ import annotations

import argparse
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
from typing import Any


IMAGE_GUIDE = (
    "本地图片可能无法随富文本稳定上传到微信公众号。复制文字排版后，请根据 "
    "image-manifest.md 按编号上传图片。如果图片已经使用可公开访问的 URL，可以尝试保留在富文本中，"
    "但不得保证公众号后台自动接管本地图片。"
)


class ArticleExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.capturing = False
        self.depth = 0
        self.parts: list[str] = []
        self.completed = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if not self.capturing and not self.completed and tag == "section" and attr_map.get("data-wechat-article") == "true":
            self.capturing = True
            self.depth = 1
            self.parts.append(self.get_starttag_text())
            return
        if self.capturing:
            if tag == "section":
                self.depth += 1
            self.parts.append(self.get_starttag_text())

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.capturing:
            self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag: str) -> None:
        if not self.capturing:
            return
        self.parts.append(f"</{tag}>")
        if tag == "section":
            self.depth -= 1
            if self.depth == 0:
                self.capturing = False
                self.completed = True

    def handle_data(self, data: str) -> None:
        if self.capturing:
            self.parts.append(data)

    def handle_entityref(self, name: str) -> None:
        if self.capturing:
            self.parts.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        if self.capturing:
            self.parts.append(f"&#{name};")

    def handle_comment(self, data: str) -> None:
        if self.capturing:
            self.parts.append(f"<!--{data}-->")

    def article_html(self) -> str:
        if not self.completed:
            raise ValueError("final HTML does not contain section[data-wechat-article=true]")
        return "".join(self.parts)


class TitleExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_h1 = False
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "h1" and not self.parts:
            self.in_h1 = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "h1":
            self.in_h1 = False

    def handle_data(self, data: str) -> None:
        if self.in_h1:
            self.parts.append(data)

    def title(self) -> str:
        return "".join(self.parts).strip() or "微信公众号文章"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_page(args: argparse.Namespace) -> dict[str, str]:
    final_html = args.final_html.read_text(encoding="utf-8")
    extractor = ArticleExtractor()
    extractor.feed(final_html)
    article_html = extractor.article_html()

    title_extractor = TitleExtractor()
    title_extractor.feed(article_html)
    title = title_extractor.title()

    template_path = args.template or Path(__file__).resolve().parent.parent / "templates" / "copy-page.html"
    template = template_path.read_text(encoding="utf-8")
    required_tokens = {"{{ARTICLE_TITLE}}", "{{ARTICLE_BODY}}", "{{IMAGE_GUIDE}}"}
    missing = {token for token in required_tokens if token not in template}
    if missing:
        raise ValueError(f"copy page template missing tokens: {sorted(missing)}")

    page = (
        template.replace("{{ARTICLE_TITLE}}", escape(title))
        .replace("{{ARTICLE_BODY}}", article_html)
        .replace("{{IMAGE_GUIDE}}", IMAGE_GUIDE)
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")

    if args.manifest:
        manifest = load_json(args.manifest)
        manifest.setdefault("workflow", {})["copy_page_status"] = "complete"
        write_json(args.manifest, manifest)

    return {"copy_page": str(args.output.resolve()), "title": title}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--final-html", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--template", type=Path)
    parser.add_argument("--manifest", type=Path)
    return parser


def main() -> int:
    result = build_page(build_parser().parse_args())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
