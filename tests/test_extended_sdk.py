"""Offline SDK regression tests. Author: Sornoski. Version: 0.2.0."""

import inspect
import json
from concurrent.futures import ThreadPoolExecutor
from importlib.resources import files
from unittest.mock import patch

import httpx
import pytest

from bisecthosting import Client, Config, OPERATIONS
from bisecthosting.cli import main
from bisecthosting.docs import create_docs_server, load_schema


@pytest.mark.parametrize("name", sorted(OPERATIONS))
def test_every_named_method_matches_provider_route(name):
    operation = OPERATIONS[name]
    seen = []
    def handler(request):
        seen.append(request)
        assert request.method == operation["method"]
        route = operation["path"]
        for parameter in operation["path_parameters"]:
            route = route.replace("{" + parameter + "}", "test-value")
        assert request.url.path == route
        return httpx.Response(200, json={"ok": True})
    with Client(Config(token="test-token", retries=0), transport=httpx.MockTransport(handler)) as client:
        method = getattr(client, name)
        assert set(operation["path_parameters"]) <= set(inspect.signature(method).parameters)
        assert operation["path"] in inspect.getdoc(method)
        assert method(**{key: "test-value" for key in operation["path_parameters"]}) == {"ok": True}
    assert len(seen) == 1


def test_full_schema_and_catalog_have_exact_operation_parity():
    schema = load_schema(original=True)
    expected = {(method.upper(), path) for path, methods in schema["paths"].items()
                for method in methods if method in {"get", "post", "patch", "put", "delete", "head", "options"}}
    assert {(value["method"], value["path"]) for value in OPERATIONS.values()} == expected
    assert len(expected) == 241


@pytest.mark.parametrize("args", [["start"], ["stop"], ["restart"],
    ["call", "send_power_action", "--path", "server=example"]])
def test_mutating_cli_defaults_to_dry_run_without_loading_credentials(args, capsys):
    if args[0] == "call" and args[1] not in OPERATIONS:
        args[1] = next(name for name, value in OPERATIONS.items()
                       if value["method"] == "POST" and value["path"] == "/api/client/servers/{server}/power")
    with patch("bisecthosting.cli.Client.from_config") as load:
        assert main(args) == 0
        load.assert_not_called()
    result = json.loads(capsys.readouterr().out)
    assert result["dry_run"] is True
    assert result["request_sent"] is False
    assert result["credentials_loaded"] is False


def test_read_only_cli_dry_run_also_needs_no_config(capsys):
    with patch("bisecthosting.cli.Client.from_config") as load:
        assert main(["status", "--dry-run"]) == 0
        load.assert_not_called()
    assert json.loads(capsys.readouterr().out)["dry_run"]


def test_explicit_execute_sends_exactly_one_power_request(capsys):
    with patch("bisecthosting.cli.Client.from_config") as load:
        server = load.return_value.__enter__.return_value.server.return_value
        assert main(["--config", "not-read-by-mock", "restart", "--execute"]) == 0
        server.power.assert_called_once_with("restart")
    assert json.loads(capsys.readouterr().out)["state_confirmed"] is False


def test_dry_run_omits_body_secrets(tmp_path, capsys):
    path = tmp_path / "body.json"
    path.write_text(json.dumps({"password": "never-echo-me"}))
    name = next(name for name, op in OPERATIONS.items() if op["method"] == "POST" and not op["path_parameters"])
    assert main(["call", name, "--json-file", str(path)]) == 0
    assert "never-echo-me" not in capsys.readouterr().out


def test_local_docs_are_read_only_offline_and_do_not_accept_credentials():
    with create_docs_server(port=0) as server, ThreadPoolExecutor(max_workers=1) as pool:
        worker = pool.submit(server.serve_forever)
        try:
            with httpx.Client(base_url=f"http://127.0.0.1:{server.server_port}", trust_env=False) as http:
                assert http.get("/docs").status_code == 200
                config = http.get("/swagger-config.js").text
                assert "supportedSubmitMethods:[]" in config
                assert "persistAuthorization:false" in config
                schema = http.get("/openapi.json").json()
                assert schema["servers"] == []
                assert "securitySchemes" not in schema.get("components", {})
                original = http.get("/upstream-openapi.json")
                assert original.content == files("bisecthosting").joinpath("openapi.json").read_bytes()
                assert http.get("/assets/swagger-ui-bundle.js").status_code == 200
                assert http.get("/assets/swagger-ui.css").status_code == 200
                assert http.post("/api/client/servers/example/power").status_code == 501
                assert http.get("/docs", headers={"Host": "attacker.example"}).status_code == 403
                assert http.get("/../../etc/passwd").status_code == 404
        finally:
            server.shutdown()
            worker.result(timeout=5)


def test_docs_cannot_bind_public_interface():
    with pytest.raises(ValueError, match="127.0.0.1"):
        create_docs_server("0.0.0.0", 0)


def test_display_schema_passes_openapi_spec_validation():
    from openapi_spec_validator import validate
    validate(load_schema())


def test_display_normalization_preserves_original_examples_and_defaults():
    from bisecthosting.docs import normalize_display_schema
    value = {"type": "string[]", "example": '["one"]', "default": ["one"],
             "x-provider": {"type": "int[]"}, "properties": {
                 "list": {"type": "int[]", "default": [1]},
                 "mode": {"type": "string", "default": "default-value"}}}
    normalize_display_schema(value)
    assert value["type"] == "array"
    assert value["items"] == {"type": "string"}
    assert value["example"] == '["one"]'
    assert value["default"] == ["one"]
    assert value["properties"]["list"] == {"type": "array", "items": {"type": "integer"}, "default": [1]}
    assert value["x-provider"] == {"type": "int[]"}
    original = load_schema(original=True)
    before = json.dumps(original, sort_keys=True)
    display = load_schema()
    assert display["components"]["schemas"] == {}
    assert original["components"]["schemas"] == []
    assert original["paths"]["/api/client"]["get"]["parameters"][8]["schema"]["type"] == "int[]"
    assert display["paths"]["/api/client"]["get"]["parameters"][8]["schema"]["type"] == "array"
    assert json.dumps(load_schema(original=True), sort_keys=True) == before
    operation_ids = [op["operationId"] for methods in display["paths"].values() for op in methods.values()
                     if isinstance(op, dict) and "operationId" in op]
    assert len(set(operation_ids)) == len(operation_ids) == 241
