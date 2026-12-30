"""The Workout class: one set of an exercise on one day."""

from dataclasses import dataclass


@dataclass
class Workout:
    """One set of an exercise on one day."""

    date: str
    exercise: str
    weight: float
    reps: int

    def volume(self) -> float:
        """Return weight x reps."""
        return self.weight * self.reps

    def to_dict(self) -> dict:
        """Return the workout as a dict, ready for JSON."""
        return {
            "date": self.date,
            "exercise": self.exercise,
            "weight": self.weight,
            "reps": self.reps,
        }


def workout_from_dict(data: dict) -> Workout:
    """Build a Workout from a dict with date, exercise, weight and reps."""
    workout = Workout(data["date"], data["exercise"], data["weight"], data["reps"])
    return workout
