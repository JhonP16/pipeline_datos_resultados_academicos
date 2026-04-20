from __future__ import annotations

import argparse
from datetime import UTC, datetime
from uuid import uuid4

import numpy as np
import pandas as pd

from src.config.settings import get_settings
from src.generation.correlations import generate_base_dataset
from src.generation.hf_enrichment import enrich_with_hf
from src.generation.quality_checks import validate_dataset
from src.generation.schema import EXPECTED_COLUMNS
from src.logger import get_logger
from src.storage.csv_writer import write_batch_csv
from src.storage.gdrive_publisher import publish_csv_if_enabled
from src.storage.publication_log import append_publication_log


logger = get_logger(__name__)


def _add_operational_columns(df: pd.DataFrame, seed: int | None = None) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    now = datetime.now(UTC)
    batch_date = now.date().isoformat()

    seconds_offset = rng.integers(0, 86400, size=len(df))
    timestamps = [
        (now.replace(hour=0, minute=0, second=0, microsecond=0)).timestamp() + int(s)
        for s in seconds_offset
    ]
    dt_values = [datetime.fromtimestamp(ts, UTC).isoformat() for ts in timestamps]

    df = df.copy()
    df.insert(0, "event_id", [str(uuid4()) for _ in range(len(df))])
    df.insert(1, "timestamp", dt_values)
    df.insert(2, "batch_date", batch_date)
    return df


def generate_dataset(rows: int, seed: int | None = None) -> pd.DataFrame:
    dataset = generate_base_dataset(num_rows=rows, seed=seed)
    dataset = enrich_with_hf(dataset)
    dataset = _add_operational_columns(dataset, seed=seed)
    dataset = dataset[EXPECTED_COLUMNS]
    validate_dataset(dataset)
    return dataset


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Genera dataset académico sintético")
    parser.add_argument("--rows", type=int, default=get_settings().batch_size)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.rows <= 0:
        raise ValueError("--rows debe ser mayor que 0")

    df = generate_dataset(rows=args.rows, seed=args.seed)
    csv_path = write_batch_csv(df)
    publication = publish_csv_if_enabled(csv_path)
    append_publication_log(
        {
            "created_at": datetime.now(UTC).isoformat(),
            "records": len(df),
            "batch_date": df.iloc[0]["batch_date"],
            "local_csv_path": str(csv_path),
            "published": publication,
        }
    )

    logger.info("Dataset generado correctamente: %s", csv_path)
    if publication["status"] == "published":
        logger.info("CSV publicado: %s", publication.get("url", ""))


if __name__ == "__main__":
    main()
