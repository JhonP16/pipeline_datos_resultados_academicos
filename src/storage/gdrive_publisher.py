from __future__ import annotations

from pathlib import Path
from typing import Any

from src.config.secrets import validate_gdrive_secrets
from src.config.settings import get_settings
from src.logger import get_logger


logger = get_logger(__name__)


def _upload_to_google_drive(file_path: Path) -> dict[str, Any]:
    settings = get_settings()

    from google.oauth2 import service_account  # type: ignore
    from googleapiclient.discovery import build  # type: ignore
    from googleapiclient.http import MediaFileUpload  # type: ignore

    credentials = service_account.Credentials.from_service_account_file(
        settings.google_service_account_json,
        scopes=["https://www.googleapis.com/auth/drive.file"],
    )

    service = build("drive", "v3", credentials=credentials, cache_discovery=False)

    metadata = {
        "name": file_path.name,
        "parents": [settings.gdrive_folder_id],
    }
    media = MediaFileUpload(str(file_path), mimetype="text/csv")

    file_obj = (
        service.files()
        .create(body=metadata, media_body=media, fields="id, webViewLink")
        .execute()
    )

    return {
        "status": "published",
        "file_id": file_obj.get("id"),
        "url": file_obj.get("webViewLink"),
    }


def publish_csv_if_enabled(file_path: Path) -> dict[str, Any]:
    settings = get_settings()
    if not settings.enable_gdrive_upload:
        return {
            "status": "skipped",
            "reason": "ENABLE_GDRIVE_UPLOAD=false",
            "local_path": str(file_path),
        }

    validation = validate_gdrive_secrets()
    if not validation.ok:
        return {
            "status": "skipped",
            "reason": f"faltan secretos: {validation.missing}",
            "local_path": str(file_path),
        }

    try:
        return _upload_to_google_drive(file_path)
    except Exception as exc:  # pragma: no cover
        logger.warning("No se pudo publicar en Google Drive: %s", exc)
        return {
            "status": "error",
            "reason": str(exc),
            "local_path": str(file_path),
        }
