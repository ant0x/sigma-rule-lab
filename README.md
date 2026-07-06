# Sigma Rule Lab

A hands-on detection engineering lab with Sigma rules, sample logs, MITRE ATT&CK mapping and small Python utilities for validation and documentation.

The goal is to keep the repository useful for SOC and blue team learning: every rule should be readable, mapped to attacker behavior, and paired with realistic false positive notes.

## What's Inside

- `rules/` Sigma rules grouped by platform
- `samples/` small JSONL event samples for analysts and tests
- `src/sigma_rule_lab/` Python CLI utilities
- `docs.md` detection engineering notes
- GitHub Actions CI that validates the rules

## Install

```bash
python -m pip install -e ".[dev]"
```

## Validate Rules

```bash
sigma-lab validate rules
```

## Generate Rule Index

```bash
sigma-lab index rules -o RULE_INDEX.md
```

## Initial Rule Set

- Suspicious PowerShell encoded command
- Possible LSASS memory dump
- Suspicious scheduled task creation
- AWS Console login without MFA

## Rule Structure

Each rule should include:

- clear title and description
- stable UUID
- log source
- detection condition
- useful fields
- false positives
- severity level
- MITRE ATT&CK tags

## Roadmap

- Add more Windows Event ID and Sysmon detections
- Add Microsoft 365 and Azure AD rules
- Add rule tests against JSONL samples
- Add Splunk / Elastic query conversion examples
- Add ATT&CK coverage matrix

## Disclaimer

This project is for defensive security, detection engineering practice and research. Test every rule in your own environment before using it in production.

