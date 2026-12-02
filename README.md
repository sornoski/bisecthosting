# bisecthosting

Unofficial Python client for the [BisectHosting Starbase API](https://games.bisecthosting.com/docs).
Maintainer: Sornoski. License: AGPL-3.0-only. Python: 3.11 or newer.

This project is not affiliated with BisectHosting. Version 0.1.0 provides an HTTP
client, external YAML/JSON configuration, server helpers, polling, a CLI and a
catalog of 239 documented operations. It does not publish to PyPI automatically.

## Installation and local build

```bash
python -m pip install .
python -m pip install -e '.[test]' build twine
python -m pytest -q
python -m build
python -m twine check dist/*
```

The build produces a universal Python wheel and source distribution in `dist/`.
Install the wheel with `python -m pip install /path/to/bisecthosting-0.1.0-py3-none-any.whl`.
For this project's local build workspace, use `/opt/libpipys/bin/python` and the
persistent checkout `/opt/libpipys/repos/bisecthosting`. No nested environment is
needed. Fedora, Ubuntu and Windows can use their own regular Python environment.

## Authentication and configuration

The API uses `Authorization: Bearer TOKEN`. No account username or password is
required. The library never saves credentials. Supply a `Config` object at runtime
or load an external YAML/JSON file. Do not place real configuration or tokens in
this repository, examples, logs or built distributions.

Example external configuration using an existing token file:

```yaml
base_url: https://games.bisecthosting.com
token_file: /private/path/starbase-token
server_id: YOUR_SERVER_IDENTIFIER
timeout: 30
retries: 2
```

Alternatively use `token_env: BISECTHOSTING_TOKEN` or `token: YOUR_TOKEN` in the
private configuration. Choose exactly one token source. `token_file` paths are
relative to the configuration file unless absolute. The token file must contain
only the complete token. POSIX configuration and token files require mode `600`;
on Windows protect them with your user ACL. Keep their containing directory private.
The token is excluded from `Config` representations. Credentials are sent only to
the configured HTTPS origin. Redirects are rejected rather than followed.

| Setting | Default | Description |
| --- | --- | --- |
| `base_url` | `https://games.bisecthosting.com` | HTTPS origin, without `/api/client`, credentials or query. |
| `token`, `token_file`, `token_env` | Required | Exactly one source of the Bearer token. |
| `server_id` | None | Optional default full UUID or short server identifier. |
| `timeout` | 30 seconds | HTTP network timeout. |
| `retries` | 2 | Retry count for GET/HEAD transport failures and HTTP 429/502/503/504; maximum 5. |

## Server usage

```python
from bisecthosting import Client

with Client.from_config('/private/path/client.yaml') as client:
    for server_item in client.iter_servers():
        print(server_item['attributes']['name'])

    server = client.server()  # Uses configured server_id.
    print(server.details())
    print(server.state())
    print(server.console(tail=200))
    print(server.list_files('/logs'))
    content = server.read_file('/logs/latest.log')
```

Explicit lifecycle operations:

```python
with Client.from_config('/private/path/client.yaml') as client:
    server = client.server('YOUR_SERVER_IDENTIFIER')
    before = server.console(1000)
    server.power('stop')
    server.wait_for_state('offline', timeout=600, poll_interval=5)
    # Perform and verify your file updates only after offline is confirmed.
    server.power('start')
    server.wait_for_state('running', timeout=600, poll_interval=5)
    after = server.console(1000)
```

`power()` accepts start, stop, restart, kill, wake, sleep, safe-stop and safe-restart.
Support for safe-stop/safe-restart depends on the server egg. A successful power
request confirms acceptance, not completion. The resources endpoint caches state
for 20 seconds, so polling must allow for delayed transitions. `running` describes
the process state and does not prove that Minecraft completed loading or is healthy.
Applications should inspect startup logs and perform their own readiness checks.

`console(tail)` accepts 1 through 1000 lines. `read_file()` uses the documented POST
file-contents endpoint and respects the panel edit-size limit; use SFTP for larger
files. `command()` explicitly sends a console command. No mutating request is
automatically retried, to avoid duplicate power signals, writes or commands.

## All documented HTTP operations

The [operation catalog](docs/operations.md) lists all 239 normalized operation keys,
HTTP methods and paths from the official OpenAPI schema used for this version.
Use the generic operation interface for endpoints without convenience methods:

```python
result = client.call(
    'get_server_resources',
    path_params={'server': 'YOUR_SERVER_IDENTIFIER'},
)
```

`call()` accepts `path_params`, query `params` and a JSON `json` body. It validates
the path parameter names and encodes each value. It does not validate every API
payload schema; consult the provider's docs for required fields and permissions.
`request(method, '/api/client/...', params=..., json=...)` is the lower-level route
interface. Response values are decoded JSON, raw text, or `None` for empty/204.
Signed external download/upload URLs must be handled separately without forwarding
the Bearer token. Live WebSocket event streaming is not implemented in this version;
the documented JWT endpoint can still be called through the generic interface.

To regenerate the catalog from a freshly downloaded official schema:

```bash
python tools/generate_catalog.py /path/to/openapi.json
```

## CLI

```bash
bisecthosting --help
bisecthosting operations
bisecthosting --config /private/path/client.yaml servers
bisecthosting --config /private/path/client.yaml status
bisecthosting --config /private/path/client.yaml --tail 500 logs
bisecthosting --config /private/path/client.yaml --server YOUR_SERVER_IDENTIFIER stop
bisecthosting --config /private/path/client.yaml start
bisecthosting --config /private/path/client.yaml restart
```

`operations` is local and needs no credentials. All other commands load the external
configuration. `--server` overrides its default server, and `--tail` selects console
line count. Power commands send a single signal and report acceptance without
waiting for state completion. Use the Python polling helper when confirmation is
required. Exit code 0 means success; 2 means configuration, API or transport failure.
CLI output and documentation are English only. Never pass a token on the command line.

## Errors and limits

Catch `APIError` for HTTP failures (`status_code` and sanitized `code`),
`TransportError` for networking failures and `StateTimeout` for state polling timeouts.
Error messages omit response bodies and request details to avoid credential leaks.
The provider documents 720 requests/minute and a separate shared limit of 5 archive
downloads/minute per user/server. GET/HEAD retries use capped exponential backoff or
a numeric `Retry-After`, capped at 30 seconds. Non-idempotent methods are not retried.

```python
from bisecthosting import APIError

try:
    server.power('stop')
except APIError as error:
    print(error.status_code, error.code)
```

## Validation and release scope

Tests use mock HTTP transport for authentication headers, redirects, retries,
pagination, response decoding, external configuration and state polling. CI builds
and tests Python 3.11/3.14 on Linux and Windows without real credentials. Live tests
must be run explicitly against your own server. Publishing a wheel to PyPI remains
a separate release step; neither the build nor CI performs an upload.
