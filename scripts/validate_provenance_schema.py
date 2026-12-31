#!/usr/bin/env python3
"""Validate published manifest/catalog against the published JSON Schemas.

Separate optional developer/CI dependency; generation and byte checks remain
standard-library only.
"""
import argparse
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

def validate(root: Path):
    for name, paths in (("manifest", sorted(root.rglob("*.manifest.json"))),
                        ("catalog", [root / "catalog.json"])):
        if not paths:
            raise ValueError(f"no {name} files found")
        schema = json.loads((root / f"{name}.schema.json").read_bytes())
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for path in paths:
            validator.validate(json.loads(path.read_bytes()))
            print(f"Schema válido: {path.name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("docs/provenance/v1"))
    validate(parser.parse_args().root)
