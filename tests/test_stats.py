from models import Workout
from stats import filter_workouts, summary_lines, volume_per_exercise

WORKOUTS = [
    Workout("2026-12-28", "bench", 70.0, 10),
    Workout("2026-12-28", "squat", 90.5, 5),
    Workout("2026-12-30", "bench", 72.5, 8),
]


def test_volume_adds_same_exercise():
    assert volume_per_exercise(WORKOUTS) == {"bench": 1280.0, "squat": 452.5}


def test_volume_per_exercise_with_empty_list():
    assert volume_per_exercise([]) == {}


def test_filter_workouts_squat():
    assert filter_workouts(WORKOUTS, "squat") == [
        Workout("2026-12-28", "squat", 90.5, 5)
    ]


def test_filter_workouts_bench():
    assert len(filter_workouts(WORKOUTS, "bench")) == 2


def test_filter_workouts_row():
    assert filter_workouts(WORKOUTS, "row") == []


def test_summary():
    assert summary_lines({"bench": 1280.0}) == ["bench: 1280.0 kg"]
