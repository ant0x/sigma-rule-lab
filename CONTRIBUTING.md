# Contributing

Contributions are welcome for defensive detections, sample logs and documentation.

## Local Setup

```bash
python -m pip install -e ".[dev]"
pytest
sigma-lab validate rules
```

## Rule Guidelines

- Prefer behavior-based detections.
- Include MITRE ATT&CK tags when possible.
- Document false positives.
- Keep samples synthetic and free from sensitive data.
- Do not include real customer logs, secrets or internal hostnames.

