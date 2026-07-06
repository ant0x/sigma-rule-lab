# Detection Notes

This lab is intentionally small and practical. Each rule should answer four questions:

- What behavior is suspicious?
- Which log source is required?
- Which MITRE ATT&CK technique does it map to?
- What are realistic false positives?

## Rule Workflow

1. Start from an attacker behavior, not from a tool name.
2. Write the Sigma rule with a small but useful selection.
3. Add sample logs that explain the detection.
4. Add false positive notes.
5. Validate with `sigma-lab validate rules`.
6. Regenerate the index with `sigma-lab index rules -o RULE_INDEX.md`.

## Current Focus Areas

- Windows process creation
- Credential access
- Persistence
- Cloud identity events

