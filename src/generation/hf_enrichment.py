from __future__ import annotations

import pandas as pd

from src.config.settings import get_settings
from src.logger import get_logger


logger = get_logger(__name__)


def enrich_with_hf(df: pd.DataFrame) -> pd.DataFrame:
    """Enriquece de forma opcional sin modificar columnas del contrato.

    Si no hay dependencias o falla el modelo, se regresa el dataframe original.
    """
    settings = get_settings()
    if not settings.enable_hf_enrichment:
        return df

    try:
        from transformers import pipeline  # type: ignore

        generator = pipeline(
            "text-generation",
            model=settings.hf_model_name,
        )

        prompt = (
            "Generate one realistic academic motivation label among "
            "low, medium, high. Answer only one label."
        )

        replacements: list[str] = []
        sample_size = min(30, len(df))
        for _ in range(sample_size):
            text = generator(prompt, max_new_tokens=settings.hf_max_new_tokens)[0][
                "generated_text"
            ].lower()
            if "high" in text:
                replacements.append("high")
            elif "low" in text:
                replacements.append("low")
            else:
                replacements.append("medium")

        if replacements:
            df = df.copy()
            for idx, value in enumerate(replacements):
                row_index = df.index[idx]
                # Ajuste limitado para introducir variabilidad controlada.
                if df.at[row_index, "motivation_level"] == "medium":
                    df.at[row_index, "motivation_level"] = value

        logger.info("Enriquecimiento con Hugging Face aplicado en muestra parcial")
        return df
    except Exception as exc:  # pragma: no cover
        logger.warning("HF enrichment desactivado por error: %s", exc)
        return df
