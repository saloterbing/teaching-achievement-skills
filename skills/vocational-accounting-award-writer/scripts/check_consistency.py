#!/usr/bin/env python3
"""Check project files against customer-confirmed canonical facts."""

from __future__ import annotations

import argparse
import fnmatch
import json
from pathlib import Path

from extract_docx_text import extract_docx


SUPPORTED = {".txt", ".md", ".docx"}


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        return extract_docx(path)
    return path.read_text(encoding="utf-8", errors="replace")


def collect_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        target = Path(raw).expanduser().resolve()
        if target.is_dir():
            files.extend(
                path for path in target.rglob("*") if path.is_file() and path.suffix.lower() in SUPPORTED
            )
        elif target.is_file() and target.suffix.lower() in SUPPORTED:
            files.append(target)
    return sorted(set(files))


def in_scope(path: Path, patterns: list[str]) -> bool:
    if not patterns:
        return True
    return any(fnmatch.fnmatch(path.name, pattern) or fnmatch.fnmatch(str(path), pattern) for pattern in patterns)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("facts", help="facts.json from the project")
    parser.add_argument("targets", nargs="+", help="Files or directories to inspect")
    parser.add_argument("--output", help="Write Markdown report")
    args = parser.parse_args()

    facts_path = Path(args.facts).expanduser().resolve()
    data = json.loads(facts_path.read_text(encoding="utf-8"))
    files = collect_files(args.targets)
    contents = {path: read_text(path) for path in files}

    issues = 0
    lines = ["# 一致性检查报告", "", f"- 事实表：`{facts_path}`", f"- 检查文件数：{len(files)}", ""]

    for fact in data.get("facts", []):
        label = fact.get("label") or fact.get("key", "未命名事实")
        canonical = str(fact.get("canonical", "")).strip()
        aliases = [str(value).strip() for value in fact.get("aliases", []) if str(value).strip()]
        required_in = fact.get("required_in", [])
        scoped = [path for path in files if in_scope(path, required_in)]

        lines.extend([f"## {label}", "", f"- 客户确认口径：`{canonical or '未填写'}`"])
        if not canonical:
            lines.append("- 状态：缺少客户确认口径")
            issues += 1
            lines.append("")
            continue

        missing = [path for path in scoped if canonical not in contents[path]] if required_in else []
        alias_hits: list[tuple[Path, str]] = []
        for path in scoped:
            for alias in aliases:
                if alias != canonical and alias in contents[path]:
                    alias_hits.append((path, alias))

        canonical_hits = [path for path in scoped if canonical in contents[path]]
        lines.append(f"- 出现确认口径的文件数：{len(canonical_hits)}")

        if missing:
            issues += len(missing)
            lines.append("- 指定文件未出现确认口径：")
            lines.extend(f"  - `{path}`" for path in missing)

        if alias_hits:
            issues += len(alias_hits)
            lines.append("- 发现其他口径：")
            lines.extend(f"  - `{path}`：`{alias}`" for path, alias in alias_hits)

        if not missing and not alias_hits:
            lines.append("- 状态：未发现与事实表冲突的写法")
        lines.append("")

    lines.extend(["## 结论", "", f"- 待处理项：{issues}", ""])
    report = "\n".join(lines)

    if args.output:
        output = Path(args.output).expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(report, encoding="utf-8")
    else:
        print(report)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())

