"""Calculations for the training tracker. No input() and no print() in the functions."""


def volume_per_exercise(workouts: list[dict]) -> dict[str, float]:
    """Return the total volume (weight x reps) per exercise."""
    volumes = {}
    for w in workouts:
        volume = w["weight"] * w["reps"]
        exercise = w["exercise"]
        volumes[exercise] = volumes.get(exercise,0) + volume
    return volumes


def summary_lines(volumes: dict[str, float]) -> list[str]:
    """Return one text line per exercise with its volume."""

    strings = []
    for name in volumes:
        s = f"{name}: {volumes[name]:.1f} kg"
        strings.append(s)
    return strings

def  filter_workouts(workouts: list[dict], exercise: str) -> list[dict]:
    """Return only the workouts of one exercise."""
    filtered = []
    for workout in workouts:
        if workout["exercise"] == exercise:
            filtered.append(workout)
    return filtered


if __name__ == "__main__":
    workouts = [
        {"date": "2026-12-01", "exercise": "bench", "weight": 70.0, "reps": 8},
        {"date": "2026-12-01", "exercise": "squat", "weight": 90.0, "reps": 5},
        {"date": "2026-12-03", "exercise": "bench", "weight": 72.5, "reps": 6},
    ]
    volumes = volume_per_exercise(workouts)
    print(volumes)
    for line in summary_lines(volumes):
        print(line)
