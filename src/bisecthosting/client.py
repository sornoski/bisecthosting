"""Starbase HTTP operations and server helpers. Author: Sornoski. Version: 0.2.0.
Contact: sornoski@gmail.com. License: LicenseRef-Sornoski-No-Sale-1.0.
"""

from __future__ import annotations

import re
import time
from collections.abc import Iterator, Mapping
from urllib.parse import quote

import httpx

from .config import Config
from .operations import OPERATIONS
from .generated import OperationsMixin


class APIError(RuntimeError):
    def __init__(self, status_code: int, code: str = "APIError"):
        self.status_code, self.code = status_code, code
        super().__init__(f"Starbase request failed: HTTP {status_code} ({code})")


class TransportError(RuntimeError):
    pass


class StateTimeout(TimeoutError):
    pass


def segment(value: str) -> str:
    if not value or value in {".", ".."}:
        raise ValueError("Path parameters must be non-empty identifiers")
    return quote(str(value), safe="")


class Client(OperationsMixin):
    def __init__(self, config: Config, *, transport: httpx.BaseTransport | None = None):
        self.config = config
        self._http = httpx.Client(base_url=config.base_url.rstrip("/"), timeout=config.timeout,
                                  follow_redirects=False, transport=transport, trust_env=False,
                                  headers={"Authorization": f"Bearer {config.token}", "Accept": "application/json",
                                           "User-Agent": "bisecthosting-python/0.2.0"})

    @classmethod
    def from_config(cls, path, **kwargs):
        return cls(Config.from_file(path), **kwargs)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def close(self):
        self._http.close()

    def request(self, method: str, path: str, *, params=None, json=None):
        method = method.upper()
        if not path.startswith("/api/client") or path.split("?", 1)[0].split("/", 3)[1:3] != ["api", "client"] or "?" in path or "#" in path:
            raise ValueError("Only relative /api/client routes are supported")
        if any(part in (".", "..") for part in path.split("/")):
            raise ValueError("Parent traversal is not supported")
        safe = method in {"GET", "HEAD"}
        for attempt in range(self.config.retries + 1):
            try:
                response = self._http.request(method, path, params=params, json=json)
            except httpx.TransportError:
                if safe and attempt < self.config.retries:
                    time.sleep(min(2 ** attempt, 10))
                    continue
                raise TransportError("Starbase transport failed; request details omitted to protect credentials") from None
            if safe and response.status_code in {429, 502, 503, 504} and attempt < self.config.retries:
                delay = response.headers.get("Retry-After", "")
                time.sleep(min(float(delay), 30) if delay.replace(".", "", 1).isdigit() else min(2 ** attempt, 10))
                continue
            if not 200 <= response.status_code < 300:
                code = "APIError"
                try:
                    candidate = response.json().get("errors", [{}])[0].get("code", "APIError")
                    if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,80}", candidate):
                        code = candidate
                except (ValueError, KeyError, IndexError, AttributeError, TypeError):
                    pass
                raise APIError(response.status_code, code)
            if response.status_code == 204 or not response.content:
                return None
            return response.json() if "json" in response.headers.get("Content-Type", "").lower() else response.text

    def call(self, operation: str, *, path_params: Mapping | None = None, params=None, json=None):
        definition = OPERATIONS[operation]
        path = definition["path"]
        names = set(re.findall(r"\{([^}]+)\}", path))
        supplied = dict(path_params or {})
        if names != set(supplied):
            raise ValueError("Path parameters do not match the operation")
        for name, value in supplied.items():
            path = path.replace("{" + name + "}", segment(str(value)))
        return self.request(definition["method"], path, params=params, json=json)

    def list_servers(self, **params):
        return self.request("GET", "/api/client", params=params)

    def iter_servers(self, **params) -> Iterator[dict]:
        page = 1
        while True:
            result = self.list_servers(**(params | {"page": page}))
            yield from result["data"]
            pagination = result.get("meta", {}).get("pagination", {})
            if page >= pagination.get("total_pages", 1):
                return
            page += 1

    def server(self, identifier: str | None = None) -> Server:
        identifier = identifier or self.config.server_id
        if not identifier:
            raise ValueError("A server identifier is required")
        return Server(self, identifier)


class Server:
    SIGNALS = {"start", "stop", "restart", "kill", "wake", "sleep", "safe-stop", "safe-restart"}

    def __init__(self, client: Client, identifier: str):
        self.client, self.identifier = client, identifier
        self.path = "/api/client/servers/" + segment(identifier)

    def details(self):
        return self.client.request("GET", self.path)

    def resources(self):
        return self.client.request("GET", self.path + "/resources")

    def state(self) -> str:
        state = self.resources()["attributes"]["current_state"]
        if state not in {"running", "offline", "starting", "stopping"}:
            raise ValueError("Unknown server power state")
        return state

    def power(self, signal: str):
        if signal not in self.SIGNALS:
            raise ValueError("Unsupported power signal")
        return self.client.request("POST", self.path + "/power", json={"signal": signal})

    def wait_for_state(self, target: str, *, timeout: float = 600, poll_interval: float = 5):
        if target not in {"running", "offline", "starting", "stopping"} or timeout <= 0 or poll_interval <= 0:
            raise ValueError("Invalid target state or polling settings")
        deadline = time.monotonic() + timeout
        while True:
            if self.state() == target:
                return
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise StateTimeout(f"Server did not reach {target} within the configured timeout")
            time.sleep(min(poll_interval, remaining))

    def console(self, tail: int = 150) -> list[str]:
        if not 1 <= tail <= 1000:
            raise ValueError("tail must be between 1 and 1000")
        result = self.client.request("GET", self.path + "/console", params={"tail": tail})
        lines = result["data"]
        if not isinstance(lines, list) or not all(isinstance(line, str) for line in lines):
            raise ValueError("Unexpected console response")
        return lines

    def command(self, command: str):
        return self.client.request("POST", self.path + "/command", json={"command": command})

    def read_file(self, path: str, *, decompress: bool = False):
        return self.client.request("POST", self.path + "/files/contents", json={"file": path, "decompress": decompress, "check_file_size": True})

    def list_files(self, directory: str = "/"):
        return self.client.request("GET", self.path + "/files/list", params={"directory": directory})
