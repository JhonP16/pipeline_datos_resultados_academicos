from __future__ import annotations

from typing import Any

import requests

from src.config.secrets import validate_databricks_secrets
from src.config.settings import get_settings


def trigger_job_run() -> dict[str, Any]:
    settings = get_settings()
    validation = validate_databricks_secrets()
    if not validation.ok:
        return {
            "status": "skipped",
            "reason": f"faltan secretos: {validation.missing}",
        }

    url = f"{settings.databricks_host.rstrip('/')}/api/2.1/jobs/run-now"
    headers = {"Authorization": f"Bearer {settings.databricks_token}"}
    payload = {"job_id": int(settings.databricks_job_id)}

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    if response.status_code >= 300:
        return {
            "status": "error",
            "reason": response.text,
            "code": response.status_code,
        }

    body = response.json()
    return {
        "status": "triggered",
        "run_id": body.get("run_id"),
        "number_in_job": body.get("number_in_job"),
    }
