#!/usr/bin/env python3
"""Build one or three local previews for the WeChat editorial layout skill."""

from __future__ import annotations

import argparse
from html import escape
import json
from pathlib import Path
import shutil

from render_wechat_html import DENSITIES, THEMES, build_outputs, parse_bool


HEADING_BY_THEME = {
    "renwu-editorial": "editorial",
    "academic-editorial": "numbered",
    "maomao-kangkang": "editorial",
}

THEME_LABELS = {
    "renwu-editorial": "人文深度长文",
    "academic-editorial": "学术清爽长文",
    "maomao-kangkang": "毛毛 / 康康纯文字",
}


def index_page(items: list[dict[str, str]], title: str) -> str:
    cards = []
    for item in items:
        theme = item["theme"]
        filename = Path(item["html"]).name
        cards.append(
            f"""<section style="box-sizing:border-box;width:410px;max-width:100%;margin:0;padding:10px;background:#FFFFFF;border:1px solid #D8DDE0;">
  <p style="margin:0 0 10px;font-size:14px;line-height:1.6;color:#33434B;"><strong>{escape(THEME_LABELS[theme])}</strong> · <a href="{escape(filename, quote=True)}" style="color:#3E6F8E;">打开原始 HTML</a></p>
  <iframe title="{escape(THEME_LABELS[theme])}" src="{escape(filename, quote=True)}" style="display:block;box-sizing:border-box;width:390px;max-width:100%;height:844px;border:1px solid #C8CDD1;background:#FFFFFF;"></iframe>
</section>"""
        )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{escape(title)} · 三主题预览</title>
</head>
<body style="margin:0;padding:24px;background:#EEF1F2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;color:#263238;">
  <main style="max-width:1280px;margin:0 auto;">
    <h1 style="margin:0 0 8px;font-size:22px;line-height:1.4;letter-spacing:0;">{escape(title)} · 三主题移动端预览</h1>
    <p style="margin:0 0 20px;color:#66757D;font-size:14px;line-height:1.7;">每个阅读框按 390 × 844 px 展示。此页面仅用于本地检查，不是微信公众号粘贴内容。</p>
    <div style="display:flex;flex-wrap:wrap;align-items:flex-start;justify-content:center;gap:18px;">
      {''.join(cards)}
    </div>
  </main>
</body>
</html>
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--theme", choices=THEMES, default="renwu-editorial")
    parser.add_argument("--all-themes", action="store_true")
    parser.add_argument("--layout-density", choices=DENSITIES, default="airy")
    parser.add_argument("--pull-quotes", choices=("auto", "off"), default="auto")
    parser.add_argument("--paragraph-polish", choices=("none", "light"), default="light")
    parser.add_argument("--preserve-wording", type=parse_bool, default=True)
    parser.add_argument(
        "--default-aliases",
        action="store_true",
        help="also write output.md and output.html from renwu-editorial",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    selected = THEMES if args.all_themes else (args.theme,)
    items: list[dict[str, str]] = []

    for theme in selected:
        item = build_outputs(
            input_path=args.input,
            output_dir=args.output_dir,
            theme=theme,
            density=args.layout_density,
            heading_style=HEADING_BY_THEME[theme],
            pull_quotes=args.pull_quotes,
            paragraph_polish=args.paragraph_polish,
            output_format="both",
            preserve_wording=args.preserve_wording,
            preview=False,
            stem=theme,
            markdown_name=f"output-{theme}.md",
            html_name=f"output-{theme}.html",
        )
        items.append(item)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    index_path = args.output_dir / "preview-index.html"
    index_path.write_text(index_page(items, items[0]["title"]), encoding="utf-8")

    if args.default_aliases:
        renwu = next((item for item in items if item["theme"] == "renwu-editorial"), None)
        if renwu is None:
            raise ValueError("--default-aliases requires renwu-editorial in the selected themes")
        shutil.copyfile(renwu["markdown"], args.output_dir / "output.md")
        shutil.copyfile(renwu["html"], args.output_dir / "output.html")

    summary = {
        "previews": items,
        "index": str(index_path.resolve()),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
