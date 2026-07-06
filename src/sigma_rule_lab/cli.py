from __future__ import annotations

import argparse
from pathlib import Path

from .index import render_markdown_index
from .rules import load_rules, validate_rule


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate and document Sigma rules.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate", help="Validate Sigma rule files.")
    validate.add_argument("path", type=Path, help="Rule file or directory.")

    index = subparsers.add_parser("index", help="Generate a Markdown rule index.")
    index.add_argument("path", type=Path, help="Rule file or directory.")
    index.add_argument("-o", "--output", type=Path, help="Output Markdown path. Defaults to stdout.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "validate":
        rules = load_rules(args.path)
        issues = [issue for rule in rules for issue in validate_rule(rule)]
        if issues:
            for issue in issues:
                print(f"{issue.path}: {issue.message}")
            return 1
        print(f"Validated {len(rules)} Sigma rule(s).")
        return 0

    if args.command == "index":
        content = render_markdown_index(load_rules(args.path))
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(content, encoding="utf-8")
        else:
            print(content)
        return 0

    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

