#!/usr/bin/env python3
"""Initialize a versioned vocational teaching-achievement application project."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


DIRECTORIES = [
    "00_项目管理/原始材料",
    "01_规则",
    "02_材料解析",
    "03_成果诊断",
    "04_成果主线",
    "05_分栏草稿",
    "06_成果报告",
    "07_图表/图表脚本",
    "07_图表/可编辑图表",
    "07_图表/PNG图表",
    "08_整合稿",
    "09_检查报告",
    "99_最终交付",
]


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", help="Project directory to create")
    parser.add_argument("--name", help="Project display name")
    args = parser.parse_args()

    root = Path(args.project_dir).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    for directory in DIRECTORIES:
        (root / directory).mkdir(parents=True, exist_ok=True)

    project_name = args.name or root.name
    today = date.today().isoformat()

    write_json(
        root / "00_项目管理" / "project.json",
        {
            "project_name": project_name,
            "created_at": today,
            "status": "DRAFT",
            "application_level": "",
            "recommendation_channel": "",
            "education_level": "",
            "target_award_level": "",
            "professional_category": "",
            "achievement_category": "",
            "deadline": "",
            "current_stage": "规则确认",
        },
    )
    write_json(
        root / "00_项目管理" / "facts.json",
        {
            "facts": [
                {
                    "key": "achievement_name",
                    "label": "成果名称",
                    "canonical": "",
                    "aliases": [],
                    "required_in": [],
                    "status": "missing",
                    "source": "",
                },
                {
                    "key": "implementation_start",
                    "label": "正式实施起始时间",
                    "canonical": "",
                    "aliases": [],
                    "required_in": [],
                    "status": "missing",
                    "source": "",
                },
                {
                    "key": "completion_date",
                    "label": "成果完成时间",
                    "canonical": "",
                    "aliases": [],
                    "required_in": [],
                    "status": "missing",
                    "source": "",
                },
            ]
        },
    )
    write_json(root / "00_项目管理" / "materials.json", {"materials": []})
    write_json(root / "00_项目管理" / "section_versions.json", {"sections": []})

    write_text(
        root / "00_项目管理" / "项目启动确认单.md",
        f"""# 项目启动确认单

- 项目名称：{project_name}
- 建立日期：{today}
- 申报层级：
- 推荐渠道：
- 教育层次：
- 目标奖项等级：
- 专业类别：
- 成果主类别：
- 截止日期：
- 工作模式：少量素材孵化 / 草稿修改 / 旧表迁移 / 图表生成

## 当前材料

待登记。

## 暂定成果定位

待诊断。

## 关键缺口

待分析。

## 下一步

加载当次通知和系统申报书，形成申报规则卡。
""",
    )
    write_text(
        root / "04_成果主线" / "问题方案创新成效矩阵.md",
        """# 问题—方案—创新—成效矩阵

| 教学问题 | 根因 | 解决方案 | 成果形态 | 创新点 | 应用效果 |
|---|---|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 | 待确认 | 待确认 |
""",
    )
    write_text(
        root / "09_检查报告" / "待确认事项.md",
        """# 待确认事项

使用以下状态：

- `provided`：客户材料明确提供
- `confirmed`：客户明确确认
- `inferred`：根据材料提炼，待客户确认
- `missing`：需要客户补充
- `conflict`：不同材料口径不一致
""",
    )

    print(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

