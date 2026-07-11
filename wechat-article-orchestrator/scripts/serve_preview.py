#!/usr/bin/env python3
"""Serve one orchestration output directory on a local-only HTTP server."""

from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
import webbrowser


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        print(f"[preview] {self.address_string()} - {format % args}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="output/<date>-<article-slug> directory")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--page", default="copy-wechat.html")
    parser.add_argument("--no-open", action="store_true", help="Do not open the default browser")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output_dir = args.output_dir.resolve()
    if not output_dir.is_dir():
        raise SystemExit(f"Output directory does not exist: {output_dir}")
    page = (output_dir / args.page).resolve()
    try:
        page.relative_to(output_dir)
    except ValueError as error:
        raise SystemExit("Preview page must stay inside the output directory") from error
    if not page.is_file():
        raise SystemExit(f"Preview page does not exist: {page}")
    if not 1 <= args.port <= 65535:
        raise SystemExit("Port must be between 1 and 65535")

    handler = partial(QuietHandler, directory=str(output_dir))
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/{args.page}"
    print(f"Serving local preview only: {url}")
    print("Press Ctrl+C to stop; no files are uploaded.")
    if not args.no_open:
        threading.Timer(0.35, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping preview server.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
