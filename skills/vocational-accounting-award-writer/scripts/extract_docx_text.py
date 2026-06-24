#!/usr/bin/env python3
"""Extract DOCX paragraphs and tables into readable Markdown using stdlib only."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}


def qn(tag: str) -> str:
    return f"{{{W_NS}}}{tag}"


def text_of(element: ET.Element) -> str:
    parts = [node.text or "" for node in element.findall(".//w:t", NS)]
    return "".join(parts).strip()


def extract_docx(path: Path) -> str:
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))

    body = root.find("w:body", NS)
    if body is None:
        return ""

    output: list[str] = [f"# {path.name}", ""]
    table_number = 0

    for child in body:
        if child.tag == qn("p"):
            value = text_of(child)
            if value:
                output.extend([value, ""])
        elif child.tag == qn("tbl"):
            table_number += 1
            rows: list[list[str]] = []
            for row in child.findall("./w:tr", NS):
                cells = [text_of(cell).replace("\n", " ") for cell in row.findall("./w:tc", NS)]
                if cells:
                    rows.append(cells)
            if not rows:
                continue

            width = max(len(row) for row in rows)
            normalized = [row + [""] * (width - len(row)) for row in rows]
            output.extend([f"## 表{table_number}", ""])
            output.append("| " + " | ".join(normalized[0]) + " |")
            output.append("| " + " | ".join(["---"] * width) + " |")
            for row in normalized[1:]:
                output.append("| " + " | ".join(row) + " |")
            output.append("")

    return "\n".join(output).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Input DOCX")
    parser.add_argument("--output", help="Output Markdown path; stdout when omitted")
    args = parser.parse_args()

    source = Path(args.input).expanduser().resolve()
    content = extract_docx(source)
    if args.output:
        destination = Path(args.output).expanduser().resolve()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
    else:
        sys.stdout.write(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

