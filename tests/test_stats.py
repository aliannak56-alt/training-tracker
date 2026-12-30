from stats import filter_workouts, summary_lines, volume_per_exercise

WORKOUTS = [
    {"date": "2026-12-28", "exercise": "bench", "weight": 70.0, "reps": 10},
    {"date": "2026-12-28", "exercise": "squat", "weight": 90.0, "reps": 5},
    {"date": "2026-12-30", "exercise": "bench", "weight": 72.5, "reps": 8},
]


def test_volume_adds_same_exercise():
    assert volume_per_exercise(WORKOUTS) == {"bench": 1280.0, "squat": 450.0}

def test_volume_per_exercise_with_empty_list():
    assert volume_per_exercise([]) == {}

def test_filter_workouts_squat():
    assert filter_workouts(WORKOUTS,"squat") == [ {"date": "2026-12-28", "exercise": "squat", "weight": 90.0, "reps": 5}]

def test_filter_workouts_bench():
    assert len(filter_workouts(WORKOUTS,"bench")) == 2

def test_filter_workouts_row():
    assert filter_workouts(WORKOUTS,"row") == []

def test_summary():
    assert summary_lines({"bench": 1280.0}) == ["bench: 1280.0 kg"]   





# your tests here
