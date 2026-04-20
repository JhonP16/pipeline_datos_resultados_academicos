from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

from src.config.settings import get_settings


def write_batch_csv(df: pd.DataFrame) -> Path:
    settings = get_settings()
    batch_date = str(df.iloc[0]["batch_date"])

    target_dir = settings.output_dir / batch_date
    target_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    file_path = target_dir / f"academic_results_{timestamp}.csv"
    df.to_csv(file_path, index=False)
    return file_path
