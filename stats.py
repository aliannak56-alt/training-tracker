"""Calculations for the training tracker. No input() and no print() in the functions."""

from models import Workout


def volume_per_exercise(workouts: list[Workout]) -> dict[str, float]:
    """Return the total volume (weight x reps) per exercise."""
    volumes = {}
    for w in workouts:
        volume = w.volume()
        exercise = w.exercise
        volumes[exercise] = volumes.get(exercise, 0) + volume
    return volumes


def summary_lines(volumes: dict[str, float]) -> list[str]:
    """Return one text line per exercise with its volume."""

    strings = []
    for name, value in volumes.items():
        s = f"{name}: {value:.1f} kg"
        strings.append(s)
    return strings


def filter_workouts(workouts: list[Workout], exercise: str) -> list[Workout]:
    """Return only the workouts of one exercise."""
    filtered = []
    for workout in workouts:
        if workout.exercise == exercise:
            filtered.append(workout)
    return filtered
