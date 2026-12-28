"""External credential loading. Author: Sornoski. Version: 0.2.0.
Contact: sornoski@gmail.com. License: LicenseRef-Sornoski-No-Sale-1.0.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

import yaml


def read_private(path: Path) -> str:
    path = path.expanduser().resolve(strict=True)
    if os.name == "posix" and path.stat().st_mode & 0o077:
        raise ValueError("Credential files require private permissions (chmod 600)")
    return path.read_text(encoding="utf-8-sig")


@dataclass(frozen=True)
class Config:
    token: str = field(repr=False)
    base_url: str = "https://games.bisecthosting.com"
    server_id: str | None = None
    timeout: float = 30
    retries: int = 2

    def __post_init__(self):
        url = urlsplit(self.base_url)
        if url.scheme != "https" or not url.netloc or url.username or url.password or url.query or url.fragment or url.path not in ("", "/"):
            raise ValueError("base_url must be an HTTPS origin without credentials or a path")
        if not isinstance(self.token, str) or not self.token or any(character.isspace() for character in self.token):
            raise ValueError("A non-empty single Bearer token is required")
        if self.timeout <= 0 or not 0 <= self.retries <= 5:
            raise ValueError("timeout must be positive; retries must be between zero and five")

    @classmethod
    def from_file(cls, path: str | Path) -> Config:
        path = Path(path).expanduser().resolve(strict=True)
        text = read_private(path)
        data = json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)
        if not isinstance(data, dict):
            raise ValueError("Configuration must be a YAML or JSON mapping")
        sources = [name for name in ("token", "token_file", "token_env") if name in data]
        if len(sources) != 1:
            raise ValueError("Set exactly one of token, token_file or token_env")
        values = {key: value for key, value in data.items() if key not in sources}
        source = sources[0]
        if source == "token_file":
            token_path = Path(data[source]).expanduser()
            token = read_private(token_path if token_path.is_absolute() else path.parent / token_path).strip()
        elif source == "token_env":
            token = os.environ.get(data[source], "")
        else:
            token = data[source]
        if set(values) - {"base_url", "server_id", "timeout", "retries"}:
            raise ValueError("Unknown configuration fields")
        return cls(token=token, **values)
