import pandas as pd


def test_gold_kpi_contract_example() -> None:
    df = pd.DataFrame(
        {
            "motivation_level": ["low", "high"],
            "socioeconomic_level": [1, 5],
            "avg_exam_score": [45.1, 86.5],
            "avg_studied_hours": [2.4, 8.7],
            "avg_attendance": [67.0, 95.0],
            "students_count": [100, 100],
            "corr_study_exam": [0.42, 0.61],
        }
    )
    expected_cols = {
        "motivation_level",
        "socioeconomic_level",
        "avg_exam_score",
        "avg_studied_hours",
        "avg_attendance",
        "students_count",
        "corr_study_exam",
    }
    assert set(df.columns) == expected_cols
