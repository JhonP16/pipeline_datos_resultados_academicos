from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.config.settings import get_settings


def append_publication_log(payload: dict[str, Any]) -> Path:
    settings = get_settings()
    log_path = settings.publication_log_path
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=True) + "\n")

    return log_path
