from src.generation.generate_dataset import generate_dataset


def test_generate_dataset_shape_and_columns() -> None:
    df = generate_dataset(rows=50, seed=10)
    assert len(df) == 50
    assert "event_id" in df.columns
    assert "exam_score" in df.columns


def test_generate_dataset_event_id_unique() -> None:
    df = generate_dataset(rows=120, seed=11)
    assert df["event_id"].is_unique
