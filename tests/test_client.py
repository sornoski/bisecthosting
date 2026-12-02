import json
import os
from pathlib import Path
from unittest.mock import patch

import httpx
import pytest

from bisecthosting import APIError, Client, Config, OPERATIONS, StateTimeout, TransportError


def client(handler, retries=0):
    return Client(Config(token="unit-test-secret", retries=retries), transport=httpx.MockTransport(handler))


def test_authorization_and_server_state():
    def handler(request):
        assert request.headers["Authorization"] == "Bearer unit-test-secret"
        assert request.url.path == "/api/client/servers/example/resources"
        return httpx.Response(200, json={"attributes": {"current_state": "running"}})
    with client(handler) as api:
        assert api.server("example").state() == "running"
        assert "unit-test-secret" not in repr(api.config)


def test_power_uses_documented_signal_and_does_not_repeat_post():
    calls = []
    def handler(request):
        calls.append(request)
        assert json.loads(request.content) == {"signal": "stop"}
        return httpx.Response(503)
    with client(handler, retries=2) as api, pytest.raises(APIError):
        api.server("example").power("stop")
    assert len(calls) == 1


def test_get_rate_limit_retries_and_respects_bounded_delay():
    calls = []
    def handler(request):
        calls.append(request)
        return httpx.Response(429, headers={"Retry-After": "500"}) if len(calls) == 1 else httpx.Response(200, json={"data": []})
    with patch("time.sleep") as sleep, client(handler, retries=1) as api:
        assert api.list_servers() == {"data": []}
        sleep.assert_called_once_with(30)


def test_http_errors_do_not_echo_response_secrets():
    with client(lambda request: httpx.Response(401, json={"errors": [{"code": "AuthenticationException", "detail": "unit-test-secret"}]})) as api:
        with pytest.raises(APIError) as error:
            api.list_servers()
        assert error.value.status_code == 401
        assert "unit-test-secret" not in str(error.value)


def test_transport_errors_are_sanitized():
    def handler(request):
        raise httpx.ConnectError("unit-test-secret", request=request)
    with client(handler) as api, pytest.raises(TransportError, match="omitted") as error:
        api.list_servers()
    assert "unit-test-secret" not in str(error.value)


def test_redirect_does_not_send_token_to_another_origin():
    calls = []
    def handler(request):
        calls.append(request)
        return httpx.Response(302, headers={"Location": "https://example.org/steal"})
    with client(handler) as api, pytest.raises(APIError):
        api.list_servers()
    assert len(calls) == 1


@pytest.mark.parametrize("path", ["https://example.org/api/client", "//example.org/api/client", "/api/admin", "/api/client/../admin", "/api/client?token=bad"])
def test_unsafe_routes_rejected(path):
    with client(lambda request: httpx.Response(200)) as api, pytest.raises(ValueError):
        api.request("GET", path)


def test_catalog_operation_path_parameters():
    assert len(OPERATIONS) == 239
    def handler(request):
        assert request.url.path == "/api/client/servers/example/resources"
        return httpx.Response(200, json={"ok": True})
    with client(handler) as api:
        assert api.call("get_server_resources", path_params={"server": "example"}) == {"ok": True}
        with pytest.raises(ValueError):
            api.call("get_server_resources")


def test_console_tail_and_text_file_responses():
    with client(lambda request: httpx.Response(200, json={"data": ["Done"]})) as api:
        assert api.server("example").console(1000) == ["Done"]
        with pytest.raises(ValueError):
            api.server("example").console(1001)
    with client(lambda request: httpx.Response(200, text="log content")) as api:
        assert api.server("example").read_file("logs/latest.log") == "log content"


def test_wait_requires_expected_state_and_times_out():
    with client(lambda request: httpx.Response(200, json={"attributes": {"current_state": "running"}})) as api:
        api.server("example").wait_for_state("running", timeout=1)
        with patch("time.monotonic", side_effect=[0, 2]), pytest.raises(StateTimeout):
            api.server("example").wait_for_state("offline", timeout=1)


def test_server_pagination():
    def handler(request):
        page = int(request.url.params["page"])
        return httpx.Response(200, json={"data": [{"page": page}], "meta": {"pagination": {"total_pages": 2}}})
    with client(handler) as api:
        assert list(api.iter_servers()) == [{"page": 1}, {"page": 2}]


def test_private_yaml_and_relative_token_file(tmp_path):
    token = tmp_path / "token"
    token.write_text("unit-test-secret\n")
    token.chmod(0o600)
    config = tmp_path / "client.yaml"
    config.write_text("token_file: token\nserver_id: example\n")
    config.chmod(0o600)
    loaded = Config.from_file(config)
    assert loaded.server_id == "example"
    assert loaded.token == "unit-test-secret"
    if os.name == "posix":
        token.chmod(0o644)
        with pytest.raises(ValueError):
            Config.from_file(config)


def test_config_sources_and_origin_validation(tmp_path, monkeypatch):
    config = tmp_path / "client.json"
    config.write_text(json.dumps({"token_env": "BISECT_TEST_TOKEN"}))
    config.chmod(0o600)
    monkeypatch.setenv("BISECT_TEST_TOKEN", "unit-test-secret")
    assert Config.from_file(config).token == "unit-test-secret"
    config.write_text(json.dumps({"token": "test", "token_file": "token"}))
    with pytest.raises(ValueError):
        Config.from_file(config)
    for origin in ("http://example.org", "https://user:pass@example.org", "https://example.org/api/client"):
        with pytest.raises(ValueError):
            Config(token="test", base_url=origin)
