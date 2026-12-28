# API coverage and safety boundary

Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com.

The 2026-12-27 public provider snapshot contains **241 HTTP operations across 212
paths**. Each has a named `Client` method, an operation catalog entry and a Swagger
operation. The two additions since 0.1.0 are environment stats add-on install and
uninstall. Full HTTP coverage means request dispatch support, not an entitlement to
use every account/server feature and not full server-side payload validation.

The original provider JSON is bundled unchanged; its SHA-256 is `a0db4ac8df0273eb102e49d4ba6122ff923781ef74cb808ddacd6e069bfdde17`.
The docs viewer normalizes invalid provider info metadata and array shorthand,
uses unique Python method operation IDs, repairs empty schema maps, and removes execution
servers/security schemes and disables all submit methods. Download the original
schema to inspect the provider's original metadata and authentication definition.

## Existing public classes

- `Client`: context manager, HTTP request, catalog dispatch, every generated HTTP
  method, server listing/pagination, server facade creation and close.
- `Server`: details/resources/state, explicit power signals and bounded state
  polling, console commands/logs and file contents/listing.
- `Config`: runtime or private external YAML/JSON credential configuration.
- `APIError`, `TransportError`, `StateTimeout`: sanitized HTTP/transport/state errors.
- `DocumentationHandler`: local GET-only documentation request handler, with no
  upstream client or credential configuration.

`OperationsMixin` is generated implementation detail. CLI dry-run requires no
configuration. Explicit Python API method calls retain SDK execution semantics.
Existing server lifecycle interfaces remain callable without changing MINE or the
server. The new CLI power default is intentionally a dry-run, requiring `--execute`.

## Validation performed

The unit suite dispatches all 241 methods through HTTP mock transports; tests
cover exact method/path parity, auth, redirection, mutation retry avoidance,
credential loading, CLI dry-run and explicit execution, and the local docs server.
Only a temporary loopback HTTP server is opened in docs tests. No authenticated
provider calls, power signals, console commands, uploads, changes or real game
server tests are performed. The wheel/sdist are built and checked with Twine.

No WebSocket streaming runtime, external signed file-transfer implementation,
server readiness guarantee or publish action is claimed. Live account/server
permissions and feature-specific payloads still require the provider contract.

## Distribution status

This worktree is a review candidate, not an installed replacement or a PyPI release.
The pre-existing AGPL-3.0-only licensing is unchanged in this candidate while the
owner decides prospective licensing. Swagger UI retains its Apache-2.0 notice.

The exact display-only repairs are documented in [OpenAPI adaptations](openapi-adaptations.md). The normalized document is checked by openapi-spec-validator in the test suite.
