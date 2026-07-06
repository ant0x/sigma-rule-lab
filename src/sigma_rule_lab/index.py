from __future__ import annotations

from collections import Counter

from .rules import SigmaRule


def render_markdown_index(rules: list[SigmaRule]) -> str:
    by_level = Counter(rule.level for rule in rules)
    lines = [
        "# Sigma Rule Lab Index",
        "",
        f"Total rules: **{len(rules)}**",
        "",
        "## By Severity",
        "",
    ]
    for level in ["critical", "high", "medium", "low", "informational", "unknown"]:
        if by_level.get(level):
            lines.append(f"- `{level}`: {by_level[level]}")

    lines.extend(["", "## Rules", "", "| Title | Level | ATT&CK Tags | Path |", "| --- | --- | --- | --- |"])
    for rule in sorted(rules, key=lambda item: (item.level, item.title)):
        tags = ", ".join(f"`{tag}`" for tag in rule.attack_tags) or "n/a"
        lines.append(f"| {rule.title} | `{rule.level}` | {tags} | `{rule.path.as_posix()}` |")
    lines.append("")
    return "\n".join(lines)

