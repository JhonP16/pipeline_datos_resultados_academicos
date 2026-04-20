from __future__ import annotations

import pandas as pd

from src.generation.schema import CATEGORICAL_VALUES, EXPECTED_COLUMNS, RANGES


class DataQualityError(ValueError):
    pass


def validate_dataset(df: pd.DataFrame) -> None:
    missing_columns = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise DataQualityError(f"Faltan columnas obligatorias: {missing_columns}")

    if df["event_id"].isna().any():
        raise DataQualityError("event_id contiene valores nulos")

    if df["event_id"].duplicated().any():
        raise DataQualityError("event_id contiene duplicados")

    for column, valid_values in CATEGORICAL_VALUES.items():
        invalid = set(df[column].astype(str).str.lower()) - valid_values
        if invalid:
            raise DataQualityError(
                f"Valores inválidos en {column}: {sorted(invalid)}"
            )

    for column, (min_value, max_value) in RANGES.items():
        if ((df[column] < min_value) | (df[column] > max_value)).any():
            raise DataQualityError(
                f"Rango inválido para {column}. Esperado [{min_value}, {max_value}]"
            )

    if df["attendance"].gt(100).any():
        raise DataQualityError("attendance tiene valores > 100")

    if df["previous_scores"].gt(5).any():
        raise DataQualityError("previous_scores tiene valores > 5")
