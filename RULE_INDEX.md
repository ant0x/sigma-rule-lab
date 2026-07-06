# Sigma Rule Lab Index

Total rules: **4**

## By Severity

- `high`: 2
- `medium`: 2

## Rules

| Title | Level | ATT&CK Tags | Path |
| --- | --- | --- | --- |
| AWS Console Login Without MFA | `high` | `attack.initial_access`, `attack.persistence`, `attack.t1078` | `rules/cloud/aws_console_login_without_mfa.yml` |
| Possible LSASS Memory Dump | `high` | `attack.credential_access`, `attack.t1003.001` | `rules/windows/lsass_memory_dump.yml` |
| Suspicious PowerShell Encoded Command | `medium` | `attack.execution`, `attack.t1059.001` | `rules/windows/powershell_encoded_command.yml` |
| Suspicious Scheduled Task Creation | `medium` | `attack.persistence`, `attack.privilege_escalation`, `attack.t1053.005` | `rules/windows/schtasks_persistence.yml` |
