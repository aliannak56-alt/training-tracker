from stats import filter_workouts, summary_lines, volume_per_exercise

WORKOUTS = [
    {"date": "2026-12-28", "exercise": "bench", "weight": 70.0, "reps": 10},
    {"date": "2026-12-28", "exercise": "squat", "weight": 90.0, "reps": 5},
    {"date": "2026-12-30", "exercise": "bench", "weight": 72.5, "reps": 8},
]


def test_volume_adds_same_exercise():
    assert volume_per_exercise(WORKOUTS) == {"bench": 1280.0, "squat": 450.0}


# your tests here
