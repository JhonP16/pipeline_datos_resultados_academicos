from src.generation.generate_dataset import generate_dataset


def test_attendance_max_100() -> None:
    df = generate_dataset(rows=100, seed=20)
    assert (df["attendance"] <= 100).all()


def test_previous_scores_max_5() -> None:
    df = generate_dataset(rows=100, seed=21)
    assert (df["previous_scores"] <= 5).all()
