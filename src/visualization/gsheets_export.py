from __future__ import annotations

from typing import Any

import pandas as pd

from src.config.settings import get_settings


def export_dataframe_to_gsheets(df: pd.DataFrame) -> dict[str, Any]:
    settings = get_settings()

    if not settings.enable_gsheets_export:
        return {
            "status": "skipped",
            "reason": "ENABLE_GSHEETS_EXPORT=false",
        }

    if not settings.google_service_account_json or not settings.gsheets_spreadsheet_id:
        return {
            "status": "skipped",
            "reason": "faltan credenciales de Google Sheets",
        }

    import gspread  # type: ignore
    from google.oauth2.service_account import Credentials  # type: ignore

    creds = Credentials.from_service_account_file(
        settings.google_service_account_json,
        scopes=[
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ],
    )
    client = gspread.authorize(creds)
    spreadsheet = client.open_by_key(settings.gsheets_spreadsheet_id)

    worksheet = spreadsheet.worksheet(settings.gsheets_worksheet)
    worksheet.clear()
    worksheet.update([df.columns.tolist()] + df.astype(str).values.tolist())

    return {
        "status": "published",
        "spreadsheet_id": settings.gsheets_spreadsheet_id,
        "worksheet": settings.gsheets_worksheet,
    }
