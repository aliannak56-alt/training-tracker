"""Training tracker: add and list workouts from the terminal."""
import sys
from datetime import date
from pathlib import Path
from helpers import safe_float,ask_int
from storage import load_log,save_log
from stats import filter_workouts, summary_lines, volume_per_exercise
DATA_PATH = Path(__file__).parent / "data" / "workouts.json"


def ask_weight() -> float:
    """Ask until the user enters a weight above 0 and return it."""
    while True:
        weight = input("Weight: ")
        if safe_float(weight) is not None and safe_float(weight) > 0 :
            return safe_float(weight)
        print("Please enter a valid number.")
def  ask_exercise() -> str:
    """Ask until the user enters an exercise name and return it."""
    while True:
        exercise = input("Exercise: ").strip().lower()
        if exercise != "":
            return exercise
        print("Invalid exercise")
def ask_reps() -> int:
    """Ask until the user enters a number of reps above 0 and return it."""
    while True:
       reps = ask_int("Reps: ")
       if reps > 0:
           return reps
       print("Please enter a valid number.")


def add_workout() -> None:
    """Ask for one workout and add it to the file."""
    data = load_log(DATA_PATH)
    today = date.today().isoformat()
    exercise = ask_exercise()
    weight = ask_weight()
    reps = ask_reps()
    data.append({"date": today, "exercise": exercise, "weight": weight, "reps": reps})
    save_log(data,DATA_PATH)


def print_workouts(workouts: list[dict]) -> None:
   """Print one line per workout."""
   if not workouts:
           print("No workouts yet")
   else:
           for workout in workouts:
               s = f"{workout["date"]}  {workout["exercise"]}  {workout["weight"]} kg x {workout["reps"]}"
               print(s)


def list_workouts() -> None:
    """Print all workouts from the file."""
    data = load_log(DATA_PATH)
    print_workouts(data)


def main() -> None:
    """Read the command and run the matching function."""
    DATA_PATH.parent.mkdir(exist_ok=True)      # create data/ if it is missing
    if len(sys.argv) < 2:             # kein Befehl eingegeben
        print("Usage: uv run main.py add|list|filter|summary|count")
    elif sys.argv[1] == "add":
        add_workout()
    elif sys.argv[1] == "list":
        list_workouts()

    elif sys.argv[1] == "filter":
        data = load_log(DATA_PATH)
        if len(sys.argv) < 3:
            print("Usage: uv run main.py filter <exercise>")
        else:
            exercise = sys.argv[2].lower()
            print_workouts(filter_workouts(data,exercise))
    elif sys.argv[1] == "summary":
        data = load_log(DATA_PATH)
        volumes = volume_per_exercise(data)
        for line in summary_lines(volumes):
            print(line)
    elif sys.argv[1] == "count":
        data = load_log(DATA_PATH)
        if len(data) == 1:
            print(f"{len(data)} workout")
        else:
            print(f"{len(data)} workouts")    


    else:                             # unbekannter Befehl
       print("Usage: uv run main.py add|list|filter|summary|count")


if __name__ == "__main__":
    main()
