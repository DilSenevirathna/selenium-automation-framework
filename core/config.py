import os
from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

_ENV_KEYS = {
    "base_url": "BASE_URL",
    "browser": "BROWSER",
    "headless": "HEADLESS",
    "remote_url": "REMOTE_URL",
    "timeout": "TIMEOUT",
}


@dataclass(frozen=True)
class Settings:
    base_url: str
    browser: str
    headless: bool
    remote_url: str | None
    timeout: int
    page_load_timeout: int
    window_size: str


def _to_bool(value) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y"}


def load_settings(**cli_overrides) -> Settings:
    """Resolve settings in this order: CLI flag > environment variable > config.yaml."""
    with open(ROOT / "config" / "config.yaml", encoding="utf-8") as fh:
        values = yaml.safe_load(fh)

    for key, env_name in _ENV_KEYS.items():
        if os.getenv(env_name):
            values[key] = os.environ[env_name]

    values.update({k: v for k, v in cli_overrides.items() if v is not None})

    return Settings(
        base_url=str(values["base_url"]).rstrip("/"),
        browser=str(values["browser"]).lower(),
        headless=_to_bool(values["headless"]),
        remote_url=values.get("remote_url") or None,
        timeout=int(values["timeout"]),
        page_load_timeout=int(values["page_load_timeout"]),
        window_size=str(values["window_size"]),
    )
