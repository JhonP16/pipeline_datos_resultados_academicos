from __future__ import annotations

import numpy as np
import pandas as pd


def _clip(values: np.ndarray, min_val: float, max_val: float) -> np.ndarray:
    return np.clip(values, min_val, max_val)


def _map_levels_to_score(levels: np.ndarray) -> np.ndarray:
    mapping = {"low": 0.2, "medium": 0.6, "high": 1.0}
    return np.array([mapping[level] for level in levels], dtype=float)


def generate_base_dataset(num_rows: int, seed: int | None = None) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    socioeconomic_level = rng.integers(1, 6, size=num_rows)

    motivation_prob = np.array(
        [
            [0.55, 0.35, 0.10],
            [0.40, 0.45, 0.15],
            [0.30, 0.50, 0.20],
            [0.20, 0.50, 0.30],
            [0.15, 0.45, 0.40],
        ]
    )
    motivation_level = np.array(
        [
            rng.choice(["low", "medium", "high"], p=motivation_prob[level - 1])
            for level in socioeconomic_level
        ]
    )

    internet_prob = 0.40 + 0.12 * socioeconomic_level
    internet_access = np.where(rng.random(num_rows) < internet_prob, "yes", "no")

    access_score = socioeconomic_level + (internet_access == "yes").astype(int)
    access_to_learning_resources = np.where(
        access_score <= 3,
        "low",
        np.where(access_score <= 5, "medium", "high"),
    )

    parental_noise = rng.normal(0, 0.8, size=num_rows)
    parental_metric = socioeconomic_level + parental_noise
    parental_involvement = np.where(
        parental_metric < 2.5,
        "low",
        np.where(parental_metric < 4.5, "medium", "high"),
    )

    motivation_score = _map_levels_to_score(motivation_level)
    access_score_num = _map_levels_to_score(access_to_learning_resources)
    parental_score_num = _map_levels_to_score(parental_involvement)

    studied_hours = _clip(
        rng.normal(3.0 + 3.6 * motivation_score + 1.4 * access_score_num, 1.2),
        0.5,
        12.0,
    )

    attendance = _clip(
        rng.normal(
            55.0
            + 18.0 * motivation_score
            + 12.0 * parental_score_num
            + 6.0 * (internet_access == "yes").astype(float),
            7.0,
        ),
        45.0,
        100.0,
    )

    sleep_hours = _clip(
        rng.normal(6.8 + 0.5 * motivation_score - 0.2 * (studied_hours > 9).astype(float), 0.9),
        4.0,
        9.5,
    )

    extracurricular_prob = 0.30 + 0.25 * motivation_score + 0.08 * (socioeconomic_level >= 4)
    extracurricular_activities = np.where(
        rng.random(num_rows) < extracurricular_prob,
        "yes",
        "no",
    )

    previous_scores = _clip(
        rng.normal(
            1.0
            + 0.22 * studied_hours
            + 0.015 * attendance
            + 0.25 * motivation_score
            + 0.15 * (internet_access == "yes").astype(float),
            0.4,
        ),
        0.0,
        5.0,
    )

    exam_score = _clip(
        8.0 * studied_hours
        + 0.32 * attendance
        + 5.0 * previous_scores
        + 6.0 * motivation_score
        + 2.0 * (extracurricular_activities == "yes").astype(float)
        + rng.normal(0, 6.0, size=num_rows),
        0.0,
        100.0,
    )

    return pd.DataFrame(
        {
            "studied_hours": np.round(studied_hours, 2),
            "attendance": np.round(attendance, 2),
            "parental_involvement": parental_involvement,
            "access_to_learning_resources": access_to_learning_resources,
            "extracurricular_activities": extracurricular_activities,
            "sleep_hours": np.round(sleep_hours, 2),
            "previous_scores": np.round(previous_scores, 2),
            "motivation_level": motivation_level,
            "internet_access": internet_access,
            "socioeconomic_level": socioeconomic_level,
            "exam_score": np.round(exam_score, 2),
        }
    )
