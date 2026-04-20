EXPECTED_COLUMNS = [
    "event_id",
    "timestamp",
    "batch_date",
    "studied_hours",
    "attendance",
    "parental_involvement",
    "access_to_learning_resources",
    "extracurricular_activities",
    "sleep_hours",
    "previous_scores",
    "motivation_level",
    "internet_access",
    "socioeconomic_level",
    "exam_score",
]

CATEGORICAL_VALUES = {
    "parental_involvement": {"low", "medium", "high"},
    "access_to_learning_resources": {"low", "medium", "high"},
    "extracurricular_activities": {"yes", "no"},
    "motivation_level": {"low", "medium", "high"},
    "internet_access": {"yes", "no"},
}

RANGES = {
    "studied_hours": (0.0, 12.0),
    "attendance": (0.0, 100.0),
    "sleep_hours": (3.0, 12.0),
    "previous_scores": (0.0, 5.0),
    "socioeconomic_level": (1, 5),
    "exam_score": (0.0, 100.0),
}
