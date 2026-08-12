#!/usr/bin/env python3
"""Validate a completed WeChat article orchestration output directory."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from typing import Any


REQUIRED_FILES = (
    "original.txt",
    "editing-report.md",
    "layout.md",
    "layout.html",
    "illustration-plan.json",
    "image-manifest.md",
    "final-article.md",
    "final-wechat.html",
    "article-manifest.json",
)
REQUIRED_IMAGE_FIELDS = (
    "image_id",
    "asset_type",
    "file_name",
    "insertion_after_heading",
    "text_anchor",
    "source_excerpt",
    "illustration_goal",
    "thesis_statement",
    "selected_character",
    "global_character_render_mode",
    "image_character_render_mode",
    "selected_output_mode",
    "explicit_high_density_request",
    "mode_selection_reason",
    "low_text_strategy_reason",
    "text_density",
    "caption_budget",
    "dialogue_preferred",
    "panel_count",
    "cover_text_budget",
    "aspect_ratio",
    "caption",
    "reason_for_inclusion",
    "skill_invocation",
)
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
LOCAL_OR_PRIVATE_PATTERNS = {
    "Windows 用户目录": re.compile(r"[A-Za-z]:\\Users\\", re.IGNORECASE),
    "图像工具临时目录": re.compile(r"generated_images", re.IGNORECASE),
    "内部 filecite 占位符": re.compile(r"filecite", re.IGNORECASE),
    "AppSecret": re.compile(r"AppSecret\s*[:=]", re.IGNORECASE),
}


@dataclass
class Check:
    status: str
    name: str
    detail: str


class Report:
    def __init__(self) -> None:
        self.checks: list[Check] = []

    def add(self, status: str, name: str, detail: str) -> None:
        self.checks.append(Check(status, name, detail))

    def passed(self, name: str, detail: str) -> None:
        self.add("PASS", name, detail)

    def warn(self, name: str, detail: str) -> None:
        self.add("WARN", name, detail)

    def fail(self, name: str, detail: str) -> None:
        self.add("FAIL", name, detail)

    @property
    def failures(self) -> list[Check]:
        return [check for check in self.checks if check.status == "FAIL"]

    @property
    def warnings(self) -> list[Check]:
        return [check for check in self.checks if check.status == "WARN"]

    def render(self, output_dir: Path) -> str:
        overall = "FAIL" if self.failures else "PASS"
        lines = [
            "# 总控输出 QA 报告",
            "",
            f"- 总体结果：**{overall}**",
            f"- 检查目录：`{output_dir.name}`",
            f"- 通过：{sum(check.status == 'PASS' for check in self.checks)}",
            f"- 警告：{len(self.warnings)}",
            f"- 失败：{len(self.failures)}",
            "",
            "| 状态 | 检查项 | 结果 |",
            "| --- | --- | --- |",
        ]
        for check in self.checks:
            detail = check.detail.replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {check.status} | {check.name} | {detail} |")
        lines.extend(
            [
                "",
                "## 说明",
                "",
                "- `WARN` 表示需要人工复核，但不阻断文字版本交付。",
                "- 图片为占位符时，报告只验证任务参数和插入逻辑；角色比例、中文文字和画面内容仍需在真实出图后视觉复核。",
                "- 本报告不执行微信公众号发布，也不把任何文件上传到互联网。",
                "",
            ]
        )
        return "\n".join(lines)


class CopyScopeInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_article = False
        self.article_root_tag = ""
        self.article_root_depth = 0
        self.article_count = 0
        self.button_inside_article = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if self.in_article:
            if tag == "button":
                self.button_inside_article = True
            if tag == self.article_root_tag:
                self.article_root_depth += 1
        elif attr_map.get("id") == "article-body":
            self.article_count += 1
            self.in_article = True
            self.article_root_tag = tag
            self.article_root_depth = 1

    def handle_endtag(self, tag: str) -> None:
        if self.in_article and tag == self.article_root_tag:
            self.article_root_depth -= 1
            if self.article_root_depth == 0:
                self.in_article = False


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def normalize_heading(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = value.replace("**", "").strip()
    return re.sub(r"^(?:\d+(?:\.\d+)*|[一二三四五六七八九十]+)[、.．\s]+", "", value).strip()


def headings(markdown: str) -> set[str]:
    return {normalize_heading(match.group(1)) for match in HEADING_RE.finditer(markdown)}


def normalized_visible_text(value: str) -> str:
    value = re.sub(r"<!--.*?-->", "", value, flags=re.DOTALL)
    value = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"^#{1,6}\s+", "", value, flags=re.MULTILINE)
    value = re.sub(r"^>\s?", "", value, flags=re.MULTILINE)
    value = value.replace("**", "").replace("__", "").replace("`", "")
    return re.sub(r"\s+", "", value)


def original_chunks(value: str) -> list[str]:
    chunks: list[str] = []
    for raw in value.splitlines():
        line = raw.strip()
        if not line or line.startswith("<!--"):
            continue
        clean = normalized_visible_text(line)
        if len(clean) >= 4:
            chunks.append(clean)
    return chunks


def check_required_files(output_dir: Path, report: Report) -> bool:
    missing = [name for name in REQUIRED_FILES if not (output_dir / name).is_file()]
    images_dir = output_dir / "images"
    if missing:
        report.fail("交付文件完整性", f"缺少：{', '.join(missing)}")
    elif not images_dir.is_dir():
        report.fail("交付文件完整性", "缺少 images/ 目录")
    else:
        report.passed("交付文件完整性", "Markdown、HTML、清单、manifest、报告输入和 images/ 均存在")
    return not missing and images_dir.is_dir()


def check_json_and_render_policy(output_dir: Path, report: Report) -> tuple[dict[str, Any], dict[str, Any]]:
    try:
        manifest = load_json(output_dir / "article-manifest.json")
        plan = load_json(output_dir / "illustration-plan.json")
    except (OSError, json.JSONDecodeError) as error:
        report.fail("JSON 合法性", str(error))
        return {}, {}
    report.passed("JSON 合法性", "article-manifest.json 与 illustration-plan.json 均可解析")

    policy = manifest.get("render_policy", {})
    global_mode = policy.get("global_character_render_mode")
    source = str(policy.get("render_mode_source", ""))
    allow_override = policy.get("allow_per_image_override")
    plan_mode = plan.get("global_character_render_mode")
    if global_mode == "chibi" and plan_mode == "chibi" and allow_override is False:
        report.passed("全局 Q 版强默认", "两份清单均锁定 chibi，且默认禁止单图覆盖")
    elif global_mode == "normal" and "explicit" in source:
        report.passed("显式 normal 例外", "normal 来自明确用户要求")
    else:
        report.fail(
            "全局 Q 版强默认",
            f"manifest={global_mode!r}, plan={plan_mode!r}, source={source!r}, allow_override={allow_override!r}",
        )
    return manifest, plan


def check_original_fidelity(output_dir: Path, manifest: dict[str, Any], report: Report) -> None:
    original = read_text(output_dir / "original.txt")
    final_markdown = read_text(output_dir / "final-article.md")
    article_meta = manifest.get("article", {})
    expected_hash = str(article_meta.get("original_sha256", ""))
    actual_hash = hashlib.sha256(original.encode("utf-8")).hexdigest()
    expected_count = article_meta.get("original_character_count")

    metadata_ok = expected_hash == actual_hash and expected_count == len(original)
    if metadata_ok:
        report.passed("原文留存", "原文 SHA-256 与字符数和 manifest 记录一致")
    else:
        report.fail(
            "原文留存",
            f"SHA 记录匹配={expected_hash == actual_hash}，字符数记录={expected_count!r}，实际={len(original)}",
        )

    final_normalized = normalized_visible_text(final_markdown)
    missing = [chunk for chunk in original_chunks(original) if chunk not in final_normalized]
    if missing:
        previews = "；".join(chunk[:40] for chunk in missing[:3])
        report.fail("原文保真", f"最终 Markdown 未完整保留 {len(missing)} 个原文片段：{previews}")
    else:
        report.passed("原文保真", "所有可核查原文片段均保留在最终 Markdown 中")


def check_plan_and_insertion(output_dir: Path, manifest: dict[str, Any], plan: dict[str, Any], report: Report) -> None:
    tasks = plan.get("images")
    if not isinstance(tasks, list):
        report.fail("配图计划", "images 必须是数组")
        return

    illustration_setting = manifest.get("parameters", {}).get("illustrations")
    if not tasks:
        if illustration_setting in {"off", "auto"}:
            report.passed("配图计划", f"illustrations={illustration_setting}，本次没有必要的配图任务")
            final_markdown = read_text(output_dir / "final-article.md")
            if "ILLUSTRATION" in final_markdown:
                report.fail("无图交付", "空计划的最终 Markdown 仍含插图标记")
            else:
                report.passed("无图交付", "文字 Markdown 与 HTML 可独立交付")
        else:
            report.fail("配图计划", "illustrations=required 但 images 为空")
        return

    expected_count = manifest.get("image_count")
    if expected_count in (None, "auto") or expected_count == len(tasks):
        report.passed("配图数量", f"计划包含 {len(tasks)} 张图")
    else:
        report.fail("配图数量", f"manifest={expected_count!r}，plan={len(tasks)}")
    if len(tasks) > 6:
        report.warn("过度配图", f"计划包含 {len(tasks)} 张图，超过默认上限 6，需人工确认")
    else:
        report.passed("过度配图", "图片数量在 1-6 张范围内")

    layout_headings = headings(read_text(output_dir / "layout.md"))
    final_markdown = read_text(output_dir / "final-article.md")
    final_html = read_text(output_dir / "final-wechat.html")
    image_manifest = read_text(output_dir / "image-manifest.md")
    global_mode = str(plan.get("global_character_render_mode", ""))
    allowed_modes = {"detailed", "comic", "analogy_comic"}
    allowed_characters = {
        "maomao",
        "kangkang",
        "couple",
        "maomao_kangkang",
        "daji",
        "mentor_with_kangkang",
    }

    task_errors: list[str] = []
    normal_errors: list[str] = []
    expression_errors: list[str] = []
    insertion_errors: list[str] = []
    output_modes: set[str] = set()
    placeholder_count = 0
    generated_count = 0

    for index, task in enumerate(tasks, start=1):
        missing_fields = [field for field in REQUIRED_IMAGE_FIELDS if not str(task.get(field, "")).strip()]
        image_id = str(task.get("image_id", f"#{index}"))
        if missing_fields:
            task_errors.append(f"{image_id} 缺少 {', '.join(missing_fields)}")

        mode = str(task.get("image_character_render_mode", ""))
        task_global = str(task.get("global_character_render_mode", ""))
        override = str(task.get("explicit_user_render_override", "")).strip()
        if mode != global_mode or task_global != global_mode:
            if not override:
                task_errors.append(f"{image_id} 未继承全局 {global_mode}")
        if mode == "normal" and not override and global_mode != "normal":
            normal_errors.append(image_id)

        output_mode = str(task.get("selected_output_mode", ""))
        character = str(task.get("selected_character", ""))
        output_modes.add(output_mode)
        if output_mode not in allowed_modes:
            task_errors.append(f"{image_id} output_mode={output_mode!r} 非法")
        if character not in allowed_characters:
            task_errors.append(f"{image_id} character={character!r} 非法")

        explicit_high_density = task.get("explicit_high_density_request") is True
        asset_type = str(task.get("asset_type", ""))
        text_density = str(task.get("text_density", ""))
        panel_count = task.get("panel_count")
        dialogue_preferred = task.get("dialogue_preferred")
        if text_density not in {"low", "low_to_medium", "high"}:
            expression_errors.append(f"{image_id} text_density={text_density!r} 非法")
        if text_density == "high" and not explicit_high_density:
            expression_errors.append(f"{image_id} 未记录显式高密度请求却使用 text_density=high")
        if asset_type not in {"cover", "body_illustration", "comic", "teaching_poster", "ip_sheet"}:
            expression_errors.append(f"{image_id} asset_type={asset_type!r} 非法")
        if asset_type == "cover" and not explicit_high_density:
            if text_density != "low" or panel_count != 1 or dialogue_preferred is not False:
                expression_errors.append(f"{image_id} 默认封面必须 low、panel_count=1、dialogue_preferred=false")
            if str(task.get("cover_text_budget", "")) != "minimal":
                expression_errors.append(f"{image_id} 默认封面 cover_text_budget 必须为 minimal")
        if output_mode == "comic":
            if panel_count not in {1, 4, 6}:
                expression_errors.append(f"{image_id} comic panel_count={panel_count!r}，必须为单场景 1 或分镜 4/6")
            if dialogue_preferred is not True:
                if panel_count != 1:
                    expression_errors.append(f"{image_id} 分镜漫画未设置 dialogue_preferred=true")
        if output_mode == "analogy_comic":
            if panel_count not in {4, 6}:
                expression_errors.append(f"{image_id} analogy_comic panel_count={panel_count!r}，默认必须为 4 或 6")
            if dialogue_preferred is not True:
                expression_errors.append(f"{image_id} 类比漫画未设置 dialogue_preferred=true")
        if output_mode == "detailed" and not explicit_high_density:
            reason = str(task.get("mode_selection_reason", ""))
            if not any(token in reason for token in ("机制", "结构", "多层", "用户明确")):
                expression_errors.append(f"{image_id} detailed 缺少明确的机制/结构选型理由")

        invocation = str(task.get("skill_invocation", ""))
        required_tokens = (
            "$maomao-kangkang-illustrations",
            f"character={character}",
            f"character_render_mode={mode}",
            f"output_mode={output_mode}",
        )
        absent = [token for token in required_tokens if token not in invocation]
        if absent:
            task_errors.append(f"{image_id} 调用缺少 {', '.join(absent)}")
        if f"text_density={text_density}" not in invocation:
            expression_errors.append(f"{image_id} 调用缺少 text_density={text_density}")

        heading = normalize_heading(str(task.get("insertion_after_heading", "")))
        if heading not in layout_headings:
            insertion_errors.append(f"{image_id} 锚点不存在：{heading}")
        if image_id not in final_markdown or f'data-image-id="{image_id}"' not in final_html:
            insertion_errors.append(f"{image_id} 未同时写入最终 Markdown 与 HTML")
        if image_id not in image_manifest:
            insertion_errors.append(f"{image_id} 未写入 image-manifest.md")

        status = str(task.get("generation_status", ""))
        if status in {"generated", "approved"}:
            generated_count += 1
            file_name = str(task.get("file_name", ""))
            if not (output_dir / "images" / file_name).is_file():
                task_errors.append(f"{image_id} 标为 generated 但 images/{file_name} 不存在")
            if str(task.get("qa_status", "")) not in {"passed", "approved"}:
                report.warn("真实图片视觉 QA", f"{image_id} 已生成但 qa_status 尚未通过")
        else:
            placeholder_count += 1

    if task_errors:
        report.fail("配图任务结构", "；".join(task_errors))
    else:
        report.passed("配图任务结构", "所有任务字段、角色、模式和显式 Skill 调用完整")
    if normal_errors:
        report.fail("禁止未授权 normal", f"以下任务未经明确要求切换 normal：{', '.join(normal_errors)}")
    else:
        report.passed("禁止未授权 normal", f"全部 {len(tasks)} 个任务符合全局 {global_mode} 策略")
    if expression_errors:
        report.fail("少文字与情节化路由", "；".join(expression_errors))
    else:
        report.passed("少文字与情节化路由", "逐图均记录高密度授权、选型理由和文本预算，未发现无授权 high")
    if insertion_errors:
        report.fail("锚点与图文插入", "；".join(insertion_errors))
    else:
        report.passed("锚点与图文插入", "每张图均紧跟指定标题并写入两种最终格式和图片清单")

    if placeholder_count:
        report.warn(
            "图像生成回退",
            f"{placeholder_count} 张图使用明确占位，{generated_count} 张已生成；文字版本仍可独立交付",
        )
    else:
        report.passed("图像生成", f"{generated_count} 张图片文件均存在")

    required_test_modes = {"detailed", "comic", "analogy_comic"}
    if len(tasks) == 3 and required_test_modes.issubset(output_modes):
        report.passed("三类 Q 版表达模式", "端到端样例覆盖 detailed、comic、analogy_comic")
    else:
        report.warn("三类 Q 版表达模式", f"本次实际模式：{', '.join(sorted(output_modes))}")


def check_html_and_copy_page(output_dir: Path, manifest: dict[str, Any], report: Report) -> None:
    final_html = read_text(output_dir / "final-wechat.html")
    copy_path = output_dir / "copy-wechat.html"
    delivery_mode = manifest.get("parameters", {}).get("delivery_mode", "copy_page")
    copy_html = read_text(copy_path) if copy_path.is_file() else ""

    final_lower = final_html.lower()
    if "data-wechat-article=\"true\"" not in final_lower:
        report.fail("微信正文容器", "final-wechat.html 缺少 data-wechat-article=true")
    elif "<link" in final_lower or "@import" in final_lower or "<script" in final_lower:
        report.fail("微信内联样式", "正文 HTML 含外部样式或脚本依赖")
    elif "style=" not in final_lower:
        report.fail("微信内联样式", "正文 HTML 未检测到内联 style")
    else:
        report.passed("微信内联样式", "正文 HTML 使用内联样式，且无 link/import/script 依赖")

    mobile_html = copy_html or final_html
    viewport_ok = 'name="viewport"' in mobile_html.lower() and "width=device-width" in mobile_html.lower()
    compact_html = final_html.replace(" ", "")
    if "<figure" not in final_lower:
        responsive_media = True
    elif "<img" in final_lower:
        responsive_media = "width:100%;max-width:100%;height:auto" in compact_html
    else:
        responsive_media = (
            'data-generation-status="placeholder"' in final_html
            and "box-sizing:border-box;width:100%" in compact_html
        )
    suspicious_min_width = re.findall(r"min-width\s*:\s*(\d+)px", mobile_html, flags=re.IGNORECASE)
    too_wide = [value for value in suspicious_min_width if int(value) > 390]
    if viewport_ok and responsive_media and not too_wide:
        report.passed("390px 移动端基础约束", "viewport、响应式图片和窄屏宽度约束均存在")
    else:
        report.fail(
            "390px 移动端基础约束",
            f"viewport={viewport_ok}, responsive_media={responsive_media}, min-width>390={too_wide}",
        )

    if delivery_mode == "files_only" and not copy_path.is_file():
        report.passed("富文本复制范围", "delivery_mode=files_only，按要求未生成复制页")
        return
    if not copy_path.is_file():
        report.fail("富文本复制范围", "delivery_mode=copy_page 但缺少 copy-wechat.html")
        return

    inspector = CopyScopeInspector()
    inspector.feed(copy_html)
    required_copy_tokens = (
        'getElementById("article-body")',
        "article.innerHTML",
        "article.innerText",
        "ClipboardItem",
        '"text/html"',
        '"text/plain"',
        "navigator.clipboard.write",
        'document.execCommand("copy")',
        "range.selectNodeContents(article)",
    )
    missing_tokens = [token for token in required_copy_tokens if token not in copy_html]
    if inspector.article_count == 1 and not inspector.button_inside_article and not missing_tokens:
        report.passed("富文本复制范围", "按钮仅复制 article-body，并同时支持 HTML、纯文本和兼容回退")
    else:
        report.fail(
            "富文本复制范围",
            f"article-body 数={inspector.article_count}, 内含按钮={inspector.button_inside_article}, 缺少={missing_tokens}",
        )


def check_privacy(output_dir: Path, report: Report) -> None:
    scanned: list[Path] = []
    hits: list[str] = []
    for path in output_dir.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".txt", ".md", ".html", ".json"}:
            continue
        scanned.append(path)
        text = read_text(path)
        for label, pattern in LOCAL_OR_PRIVATE_PATTERNS.items():
            if pattern.search(text):
                hits.append(f"{path.name}: {label}")
    if hits:
        report.fail("隐私与临时路径", "；".join(hits))
    else:
        report.passed("隐私与临时路径", f"扫描 {len(scanned)} 个文本文件，未发现本地用户路径、临时图像目录、密钥或内部占位符")


def validate(output_dir: Path) -> Report:
    report = Report()
    if not output_dir.is_dir():
        report.fail("输出目录", f"目录不存在：{output_dir}")
        return report
    if not check_required_files(output_dir, report):
        return report
    manifest, plan = check_json_and_render_policy(output_dir, report)
    if not manifest or not plan:
        return report
    check_original_fidelity(output_dir, manifest, report)
    check_plan_and_insertion(output_dir, manifest, plan, report)
    check_html_and_copy_page(output_dir, manifest, report)
    check_privacy(output_dir, report)
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="output/<date>-<article-slug> directory")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output_dir = args.output_dir.resolve()
    report = validate(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "qa-report.md"
    report_path.write_text(report.render(output_dir), encoding="utf-8")
    manifest_path = output_dir / "article-manifest.json"
    if manifest_path.is_file():
        try:
            manifest = load_json(manifest_path)
            workflow = manifest.setdefault("workflow", {})
            workflow["qa_status"] = "failed" if report.failures else "passed"
            workflow["status"] = "qa_failed" if report.failures else "complete"
            manifest_path.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        except (OSError, json.JSONDecodeError):
            pass
    print(
        json.dumps(
            {
                "status": "FAIL" if report.failures else "PASS",
                "qa_report": str(report_path),
                "checks": len(report.checks),
                "warnings": len(report.warnings),
                "failures": len(report.failures),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 1 if report.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
