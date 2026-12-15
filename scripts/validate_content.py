#!/usr/bin/env python3
"""Validate metadata files for community knowledge entries."""
from pathlib import Path
import sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
SCHEMAS = {
    "metadata.yml": ROOT / "schemas" / "knowledge-entry.schema.json",
    "tool.yml": ROOT / "schemas" / "tool-entry.schema.json",
}

def main() -> int:
    import json
    errors = []
    checked = 0

    for metadata_name, schema_path in SCHEMAS.items():
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for path in KNOWLEDGE.rglob(metadata_name):
            checked += 1
            try:
                data = yaml.safe_load(path.read_text(encoding="utf-8"))
                for error in validator.iter_errors(data):
                    errors.append(f"{path.relative_to(ROOT)}: {error.message}")
            except Exception as exc:
                errors.append(f"{path.relative_to(ROOT)}: could not parse YAML: {exc}")

    if errors:
        print("Content validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Content validation passed. Metadata files checked: {checked}")
    print("No knowledge entries are required; an empty knowledge directory is valid.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
