"""Regenerate the route catalog from an externally downloaded official OpenAPI JSON."""

import argparse
import hashlib
import json
import re
from pathlib import Path


def generate(source, root):
    schema = json.loads(source.read_text(encoding="utf-8-sig"))
    operations = {}
    for path, methods in schema["paths"].items():
        for method, operation in methods.items():
            if method not in {"get", "post", "put", "patch", "delete", "head", "options"}:
                continue
            key = re.sub(r"[^a-z0-9]+", "_", operation["operationId"].lower()).strip("_")
            if key in operations:
                key += "_" + method
            if key in operations:
                raise ValueError("Duplicate operation key")
            operations[key] = {"method": method.upper(), "path": path, "operation_id": operation["operationId"]}
    operations = dict(sorted(operations.items()))
    output = root / "src/bisecthosting/operations.py"
    output.write_text('"""Generated route catalog from the official Starbase OpenAPI schema."""\n\nOPERATIONS = '
                      + json.dumps(operations, indent=4) + "\n")
    reference = root / "docs/operations.md"
    reference.parent.mkdir(exist_ok=True)
    reference.write_text("# Operation catalog\n\nSource: https://games.bisecthosting.com/api-docs/openapi.json\n\n"
                         + "Schema SHA256: " + hashlib.sha256(source.read_bytes()).hexdigest()
                         + "\n\n| Operation key | Method | Route |\n| --- | --- | --- |\n"
                         + "\n".join(f"| `{key}` | {item['method']} | `{item['path']}` |" for key, item in operations.items()) + "\n")
    print(f"Generated {len(operations)} operations")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path)
    generate(parser.parse_args().schema, Path(__file__).resolve().parents[1])
