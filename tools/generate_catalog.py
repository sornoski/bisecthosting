"""Generate the Starbase SDK catalog. Author: Sornoski. Version: 0.2.0.
Contact: sornoski@gmail.com. Input is an externally downloaded public schema.
"""

import argparse
import hashlib
import json
import keyword
import pprint
import re
from pathlib import Path


HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}


def generate(source, root):
    raw = source.read_bytes()
    schema = json.loads(raw.decode("utf-8-sig"))
    operations = {}
    for path, methods in schema["paths"].items():
        for method, operation in methods.items():
            if method not in HTTP_METHODS:
                continue
            key = re.sub(r"[^a-z0-9]+", "_", operation["operationId"].lower()).strip("_")
            if key in operations:
                key += "_" + method
            if key in operations or not key.isidentifier() or keyword.iskeyword(key):
                raise ValueError("Invalid or duplicate operation key")
            names = re.findall(r"\{([^}]+)\}", path)
            if any(not name.isidentifier() or keyword.iskeyword(name) or name in {"self", "params", "json"} for name in names):
                raise ValueError("Unsupported path parameter identifier")
            operations[key] = {"method": method.upper(), "path": path,
                               "operation_id": operation["operationId"],
                               "summary": operation.get("summary", operation["operationId"]),
                               "path_parameters": names,
                               "content_types": list(operation.get("requestBody", {}).get("content", {}))}
    operations = dict(sorted(operations.items()))
    package = root / "src/bisecthosting"
    package.joinpath("operations.py").write_text(
        '"""Generated official Starbase route catalog. Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com."""\n\nOPERATIONS = '
        + pprint.pformat(operations, sort_dicts=False, width=100) + "\n", encoding="utf-8")
    lines = ['"""Generated HTTP methods. Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com."""',
             "", "from __future__ import annotations", "", "", "class OperationsMixin:",
             '    """All documented HTTP operations; use call() for programmatic dispatch."""']
    for key, definition in operations.items():
        arguments = ", ".join(["self", "*"] + definition["path_parameters"] + ["params=None", "json=None"])
        mapping = "{" + ", ".join(repr(name) + ": " + name for name in definition["path_parameters"]) + "}"
        doc = definition["summary"] + " " + definition["method"] + " " + definition["path"]
        lines.extend(["", f"    def {key}({arguments}):", "        " + repr(doc),
                      f"        return self.call({key!r}, path_params={mapping}, params=params, json=json)"])
    package.joinpath("generated.py").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if source.resolve() != package.joinpath("openapi.json").resolve():
        package.joinpath("openapi.json").write_bytes(raw)
    reference = root / "docs/operations.md"
    reference.parent.mkdir(exist_ok=True)
    reference.write_text("# Operation catalog\n\nSource: https://games.bisecthosting.com/api-docs/openapi.json\n\n"
        + "Schema SHA256: " + hashlib.sha256(raw).hexdigest()
        + "\n\n| Python method / operation key | Method | Route |\n| --- | --- | --- |\n"
        + "\n".join(f"| `{key}` | {item['method']} | `{item['path']}` |" for key, item in operations.items()) + "\n")
    print(f"Generated {len(operations)} operations")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path)
    generate(parser.parse_args().schema, Path(__file__).resolve().parents[1])
