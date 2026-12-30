from models import Workout, workout_from_dict

BENCH_DICT = {"date": "2026-12-28", "exercise": "bench", "weight": 70.0, "reps": 10}


def test_volume():
    workout = Workout("2026-12-28", "bench", 70.0, 10)
    assert workout.volume() == 700.0

def test_to_dict():
    workout = Workout("2026-12-28", "bench", 70.0, 10)
    assert workout.to_dict() == BENCH_DICT

def test_workout_from_dict():
    workout = Workout("2026-12-28", "bench", 70.0, 10)
    assert workout_from_dict(BENCH_DICT) == workout

# your tests here
