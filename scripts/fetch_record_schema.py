"""
Refresh the vendored copy of the E-Link 2 record JSON schema.

    uv run python scripts/fetch_record_schema.py

The schema drives tests/test_schema_drift.py, which fails when the pydantic
models in src/elinkapi/ no longer match it. Re-run this script, then the tests,
to see what changed upstream.
"""

import json
import pathlib
import sys

import requests

SCHEMA_URL = "https://www.osti.gov/elink2api/record-schema"
TARGET = pathlib.Path(__file__).resolve().parent.parent / "tests" / "data" / "record-schema.json"


def main() -> int:
    response = requests.get(SCHEMA_URL, timeout=30)
    response.raise_for_status()
    schema = response.json()  # fail loudly if the payload is not JSON

    TARGET.write_text(json.dumps(schema, indent=4) + "\n")
    print(f"Wrote {TARGET} ({len(schema.get('properties', {}))} record properties)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
