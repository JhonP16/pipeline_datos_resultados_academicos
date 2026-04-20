from __future__ import annotations

from dataclasses import dataclass

from src.config.settings import get_settings


@dataclass(frozen=True)
class SecretValidationResult:
    ok: bool
    missing: list[str]


def validate_gdrive_secrets() -> SecretValidationResult:
    settings = get_settings()
    required = [
        ("GOOGLE_SERVICE_ACCOUNT_JSON", settings.google_service_account_json),
        ("GDRIVE_FOLDER_ID", settings.gdrive_folder_id),
    ]
    missing = [name for name, value in required if not value]
    return SecretValidationResult(ok=not missing, missing=missing)


def validate_databricks_secrets() -> SecretValidationResult:
    settings = get_settings()
    required = [
        ("DATABRICKS_HOST", settings.databricks_host),
        ("DATABRICKS_TOKEN", settings.databricks_token),
        ("DATABRICKS_JOB_ID", settings.databricks_job_id),
    ]
    missing = [name for name, value in required if not value]
    return SecretValidationResult(ok=not missing, missing=missing)
