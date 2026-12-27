"""BisectHosting server CLI. Author: Sornoski. Version: 0.2.0.
Contact: sornoski@gmail.com. License: LicenseRef-Sornoski-No-Sale-1.0.
All output is English. Mutating CLI operations require --execute.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from . import APIError, Client, OPERATIONS, StateTimeout, TransportError, __version__
from .docs import load_schema, serve_docs


def pairs(values):
    result = {}
    for value in values:
        key, separator, item = value.partition("=")
        if not separator or not key or key in result:
            raise ValueError("Parameters require unique NAME=VALUE pairs")
        result[key] = item
    return result


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--config", help="Private external YAML/JSON configuration; not needed for dry-runs or docs")
    parser.add_argument("--server", help="Override configured server identifier")
    parser.add_argument("--tail", type=int, default=150, help="Console lines (1-1000)")
    commands = parser.add_subparsers(dest="operation", required=True)
    commands.add_parser("operations", help="List every supported HTTP operation locally")
    schema = commands.add_parser("schema", help="Print the original public provider OpenAPI schema")
    schema.add_argument("--output", type=Path, help="Save schema locally instead of stdout")
    docs = commands.add_parser("docs", help="Serve read-only Swagger UI on loopback; no credentials required")
    docs.add_argument("--port", type=int, default=8766)
    docs.add_argument("--open-browser", action="store_true")
    for name in ("servers", "status", "logs", "start", "stop", "restart"):
        command = commands.add_parser(name, help="Read server data" if name in {"servers", "status", "logs"} else "Preview power action unless --execute is present")
        command.add_argument("--dry-run", action="store_true", help="Preview without credentials or network calls")
        if name in {"start", "stop", "restart"}:
            command.add_argument("--execute", action="store_true", help="Send one power request; acceptance is not completion")
    call = commands.add_parser("call", help="Invoke any documented operation; mutations default to dry-run")
    call.add_argument("name", choices=sorted(OPERATIONS), metavar="OPERATION")
    call.add_argument("--path", action="append", default=[], metavar="NAME=VALUE", help="Path parameter; repeat as needed")
    call.add_argument("--query", action="append", default=[], metavar="NAME=VALUE", help="Query parameter; repeat as needed")
    call.add_argument("--json-file", type=Path, help="UTF-8 JSON request body; no credentials on command line")
    call.add_argument("--dry-run", action="store_true", help="Preview any operation without network calls")
    call.add_argument("--execute", action="store_true", help="Allow a mutating HTTP operation; no automatic retry")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.operation == "operations":
            result = OPERATIONS
        elif args.operation == "schema":
            result = load_schema(original=True)
            if args.output:
                args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
                print(f"Saved provider schema: {args.output}")
                return 0
        elif args.operation == "docs":
            serve_docs(port=args.port, open_browser=args.open_browser)
            return 0
        else:
            paths = pairs(args.path) if args.operation == "call" else {}
            query = pairs(args.query) if args.operation == "call" else {}
            body = json.loads(args.json_file.read_text(encoding="utf-8")) if args.operation == "call" and args.json_file else None
            definition = OPERATIONS[args.name] if args.operation == "call" else None
            if definition and "server" in definition["path_parameters"] and args.server and "server" not in paths:
                paths["server"] = args.server
            mutation = definition["method"] not in {"GET", "HEAD", "OPTIONS"} if definition else args.operation in {"start", "stop", "restart"}
            dry_run = args.dry_run or mutation and not getattr(args, "execute", False)
            if dry_run:
                if definition and set(paths) != set(definition["path_parameters"]):
                    raise ValueError("Dry-run needs every path parameter; use --path or --server")
                result = {"dry_run": True, "operation": args.name if definition else args.operation,
                          "method": definition["method"] if definition else ("POST" if mutation else "GET"),
                          "route_template": definition["path"] if definition else None,
                          "path_parameter_names": sorted(paths), "query_parameter_names": sorted(query),
                          "body_present": body is not None, "credentials_loaded": False, "request_sent": False}
            else:
                if not args.config:
                    parser.error("--config is required for API calls")
                with Client.from_config(args.config) as client:
                    if definition:
                        if "server" in definition["path_parameters"] and "server" not in paths and client.config.server_id:
                            paths["server"] = client.config.server_id
                        result = client.call(args.name, path_params=paths, params=query, json=body)
                    elif args.operation == "servers":
                        result = client.list_servers()
                    else:
                        server = client.server(args.server)
                        if args.operation == "status":
                            result = {"state": server.state()}
                        elif args.operation == "logs":
                            result = server.console(args.tail)
                        else:
                            server.power(args.operation)
                            result = {"signal": args.operation, "accepted": True, "state_confirmed": False}
        print(json.dumps(result, indent=2))
    except (APIError, TransportError, StateTimeout) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    except (ValueError, OSError, KeyError, TypeError):
        print("ERROR: Invalid configuration, parameters or local file; sensitive details omitted", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
