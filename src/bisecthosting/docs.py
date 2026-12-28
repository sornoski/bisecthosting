"""Local read-only Swagger documentation. Author: Sornoski. Version: 0.2.0.
Contact: sornoski@gmail.com. License: LicenseRef-Sornoski-No-Sale-1.0.
"""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from urllib.parse import urlsplit
import webbrowser

from .operations import OPERATIONS


HTML = b"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BisectHosting Python SDK - Swagger</title>
<link rel="stylesheet" href="/assets/swagger-ui.css"></head><body>
<header><h1>BisectHosting Python SDK</h1><p>Documentation only. API execution and
credential entry are disabled. No request is proxied to your game server.</p>
<p><a href="/upstream-openapi.json">Download original provider schema</a></p></header>
<div id="swagger-ui"></div><script src="/assets/swagger-ui-bundle.js"></script>
<script src="/swagger-config.js"></script></body></html>"""
CONFIG = b"""window.ui=SwaggerUIBundle({url:'/openapi.json',dom_id:'#swagger-ui',
supportedSubmitMethods:[],tryItOutEnabled:false,persistAuthorization:false,
validatorUrl:null,deepLinking:true,displayOperationId:true,
filter:true,defaultModelsExpandDepth:-1});"""


def normalize_display_schema(value):
    if isinstance(value, list):
        for item in value:
            normalize_display_schema(item)
    elif isinstance(value, dict):
        data_type = value.get("type")
        if isinstance(data_type, str) and data_type.endswith("[]"):
            item_type = data_type[:-2]
            item_type = "integer" if item_type == "int" else item_type
            if item_type not in {"integer", "number", "string", "boolean", "object", "array"}:
                raise ValueError("Unsupported provider array type")
            value["type"] = "array"
            value.setdefault("items", {"type": item_type})
        for key, child in value.items():
            if key not in {"example", "examples", "default", "enum"} and not key.startswith("x-"):
                normalize_display_schema(child)


def load_schema(*, original=False):
    schema = json.loads(files("bisecthosting").joinpath("openapi.json").read_text(encoding="utf-8"))
    if original:
        return schema
    normalize_display_schema(schema)
    schema["info"]["title"] = "BisectHosting Python SDK - official HTTP operations"
    schema["info"]["version"] = schema["info"].get("version") or "provider-snapshot"
    for key in ("license", "contact", "x-logo"):
        if not isinstance(schema["info"].get(key), dict) or key == "x-logo":
            schema["info"].pop(key, None)
    for key, value in schema.get("components", {}).items():
        if value == []:
            schema["components"][key] = {}
    schema["servers"] = []
    schema.pop("security", None)
    schema.get("components", {}).pop("securitySchemes", None)
    operation_names = {(item["method"].lower(), item["path"]): name for name, item in OPERATIONS.items()}
    for path, methods in schema["paths"].items():
        for method, definition in methods.items():
            if isinstance(definition, dict):
                definition.pop("security", None)
                if (method, path) in operation_names:
                    definition["operationId"] = operation_names[(method, path)]
    return schema


class DocumentationHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def do_GET(self):
        allowed_hosts = {f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}"}
        if self.headers.get("Host") not in allowed_hosts:
            self.send_error(403, "Loopback host required")
            return
        path = urlsplit(self.path).path
        if path in {"/", "/docs", "/docs/"}:
            body, content_type = HTML, "text/html; charset=utf-8"
        elif path == "/swagger-config.js":
            body, content_type = CONFIG, "text/javascript; charset=utf-8"
        elif path in {"/openapi.json", "/upstream-openapi.json"}:
            original = path == "/upstream-openapi.json"
            body = files("bisecthosting").joinpath("openapi.json").read_bytes() if original else json.dumps(load_schema()).encode()
            content_type = "application/json"
        elif path in {"/assets/swagger-ui.css", "/assets/swagger-ui-bundle.js"}:
            name = path.rsplit("/", 1)[-1]
            body = files("bisecthosting").joinpath("swagger_ui", name).read_bytes()
            content_type = "text/css" if name.endswith(".css") else "text/javascript"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; form-action 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)


def create_docs_server(host="127.0.0.1", port=8766):
    if host != "127.0.0.1":
        raise ValueError("Documentation must bind to 127.0.0.1")
    if not 0 <= port <= 65535:
        raise ValueError("Invalid documentation port")
    return ThreadingHTTPServer((host, port), DocumentationHandler)


def serve_docs(*, host="127.0.0.1", port=8766, open_browser=False):
    with create_docs_server(host, port) as server:
        url = f"http://127.0.0.1:{server.server_port}/docs"
        print(f"Read-only Swagger UI: {url}", flush=True)
        if open_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", choices=["127.0.0.1"])
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--open-browser", action="store_true")
    args = parser.parse_args(argv)
    serve_docs(host=args.host, port=args.port, open_browser=args.open_browser)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
