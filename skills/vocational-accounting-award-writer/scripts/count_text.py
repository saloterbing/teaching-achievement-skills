#!/usr/bin/env python3
"""Count Chinese application text and optionally enforce a conservative limit."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from extract_docx_text import extract_docx


HAN_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
LATIN_TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:[._/-][A-Za-z0-9]+)*")


def read_content(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        return extract_docx(path)
    return path.read_text(encoding="utf-8")


def count(content: str) -> dict[str, int]:
    non_whitespace = len(re.sub(r"\s+", "", content))
    han_characters = len(HAN_RE.findall(content))
    latin_tokens = len(LATIN_TOKEN_RE.findall(content))
    paragraphs = len([part for part in re.split(r"\n\s*\n", content) if part.strip()])
    return {
        "non_whitespace_characters": non_whitespace,
        "han_characters": han_characters,
        "latin_number_tokens": latin_tokens,
        "paragraphs": paragraphs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="TXT, Markdown, or DOCX file")
    parser.add_argument("--limit", type=int, help="Maximum non-whitespace characters")
    parser.add_argument("--json", action="store_true", help="Print JSON")
    args = parser.parse_args()

    path = Path(args.input).expanduser().resolve()
    result = count(read_content(path))
    result["file"] = str(path)
    if args.limit is not None:
        result["limit"] = args.limit
        result["remaining"] = args.limit - result["non_whitespace_characters"]
        result["within_limit"] = result["remaining"] >= 0

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"文件：{path}")
        print(f"非空白字符：{result['non_whitespace_characters']}")
        print(f"汉字：{result['han_characters']}")
        print(f"英文/数字词元：{result['latin_number_tokens']}")
        print(f"段落：{result['paragraphs']}")
        if args.limit is not None:
            print(f"限制：{args.limit}")
            print(f"余量：{result['remaining']}")

    if args.limit is not None and not result["within_limit"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

