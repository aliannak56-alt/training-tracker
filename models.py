"""The Workout class: one set of an exercise on one day."""

from dataclasses import dataclass

# a) the dataclass Workout with volume() and to_dict()
@dataclass
class Workout:
    date : str
    exercise : str
    weight : float
    reps : int


    def volume(self) -> float:
         return self.weight * self.reps

    def to_dict(self) -> dict:
         return {"date" : self.date , "exercise" : self.exercise , "weight" : self.weight , "reps" : self.reps}

def workout_from_dict(data: dict) -> Workout:
     workout = Workout(data["date"],data["exercise"],data["weight"],data["reps"])
     return workout
         






# b) the function workout_from_dict(data)
