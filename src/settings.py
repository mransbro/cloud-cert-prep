"""Settings load/save helpers for AWS Study CLI."""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


SETTINGS_PATH = Path(__file__).parent.parent / "settings.json"


@dataclass
class Settings:
    """User preferences persisted to disk."""
    theme: str = "dark"
    ai_enabled: bool = True
    ai_model: str = "gpt-4o-mini"
    ai_api_key: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Settings":
        """Create Settings from a dictionary with defaults."""
        return cls(
            theme=str(data.get("theme", "dark")),
            ai_enabled=bool(data.get("ai_enabled", True)),
            ai_model=str(data.get("ai_model", "gpt-4o-mini")),
            ai_api_key=str(data.get("ai_api_key", ""))
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialize settings for JSON output."""
        return asdict(self)


def load_settings() -> Settings:
    """Load settings from disk if available."""
    if not SETTINGS_PATH.exists():
        return Settings()
    try:
        data = json.loads(SETTINGS_PATH.read_text())
        settings = Settings.from_dict(data)
        if settings.theme not in ("dark", "light"):
            settings.theme = "dark"
        return settings
    except (json.JSONDecodeError, OSError, ValueError):
        return Settings()


def save_settings(settings: Settings) -> None:
    """Persist settings to disk."""
    SETTINGS_PATH.write_text(json.dumps(settings.to_dict(), indent=2))
