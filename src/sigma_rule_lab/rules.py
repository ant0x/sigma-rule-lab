from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

REQUIRED_FIELDS = {
    "title",
    "id",
    "status",
    "description",
    "author",
    "date",
    "logsource",
    "detection",
    "level",
}


@dataclass(frozen=True)
class RuleIssue:
    path: Path
    message: str


@dataclass(frozen=True)
class SigmaRule:
    path: Path
    data: dict[str, Any]

    @property
    def title(self) -> str:
        return str(self.data.get("title", "Untitled"))

    @property
    def level(self) -> str:
        return str(self.data.get("level", "unknown"))

    @property
    def tags(self) -> list[str]:
        return [str(tag) for tag in self.data.get("tags", [])]

    @property
    def attack_tags(self) -> list[str]:
        return [tag for tag in self.tags if tag.startswith("attack.")]


def find_rule_files(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted([*path.rglob("*.yml"), *path.rglob("*.yaml")])


def load_rule(path: Path) -> SigmaRule:
    payload = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"{path} does not contain a YAML object")
    return SigmaRule(path=path, data=payload)


def validate_rule(rule: SigmaRule) -> list[RuleIssue]:
    issues: list[RuleIssue] = []
    missing = sorted(REQUIRED_FIELDS - set(rule.data))
    for field in missing:
        issues.append(RuleIssue(rule.path, f"missing required field: {field}"))

    detection = rule.data.get("detection")
    if isinstance(detection, dict):
        if "condition" not in detection:
            issues.append(RuleIssue(rule.path, "detection is missing condition"))
    else:
        issues.append(RuleIssue(rule.path, "detection must be an object"))

    logsource = rule.data.get("logsource")
    if not isinstance(logsource, dict):
        issues.append(RuleIssue(rule.path, "logsource must be an object"))

    if rule.data.get("level") not in {"informational", "low", "medium", "high", "critical"}:
        issues.append(RuleIssue(rule.path, "level should be informational, low, medium, high or critical"))

    return issues


def load_rules(path: Path) -> list[SigmaRule]:
    return [load_rule(rule_file) for rule_file in find_rule_files(path)]

