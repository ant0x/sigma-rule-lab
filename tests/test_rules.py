from pathlib import Path

from sigma_rule_lab.rules import load_rules, validate_rule


def test_all_rules_are_valid() -> None:
    rules = load_rules(Path("rules"))
    assert rules
    issues = [issue for rule in rules for issue in validate_rule(rule)]
    assert issues == []


def test_rules_have_attack_mapping() -> None:
    rules = load_rules(Path("rules"))
    for rule in rules:
        assert rule.attack_tags, f"{rule.path} has no ATT&CK tags"

