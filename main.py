"""Training tracker: add and list workouts from the terminal."""
import sys
from datetime import date
from pathlib import Path
from helpers import safe_float,ask_int
from storage import load_log,save_log

DATA_PATH = Path(__file__).parent / "data" / "workouts.json"


# a) ask_weight() -> float
def ask_weight() -> float:
    while True:
        weight = input("Weight: ")
        if safe_float(weight) is not None and safe_float(weight) > 0 :
            return safe_float(weight)
        print("Please enter a valid number.")

        



# b) add_workout() -> None
def add_workout() -> None:
    data = load_log(DATA_PATH)
    today = date.today().isoformat()
    exercise = input("Exercise: ").strip().lower()
    weight = ask_weight()
    reps = ask_int("Reps: ")
    data.append({"date": today, "exercise": exercise, "weight": weight, "reps": reps})
    save_log(data,DATA_PATH)






# c) list_workouts() -> None
def list_workouts() -> None:
    data = load_log(DATA_PATH)
    if not data:
        print("No workouts yet")
    else:
        for workout in data:
            s = f"{workout["date"]}  {workout["exercise"]}  {workout["weight"]} kg x {workout["reps"]}"
            print(s)




def main() -> None:
    """Read the command and run the matching function."""
    DATA_PATH.parent.mkdir(exist_ok=True)      # create data/ if it is missing
    # d) your code here
    if len(sys.argv) < 2:             # kein Befehl eingegeben
        print("Usage: uv run main.py add|list")
    elif sys.argv[1] == "add":
        add_workout()
    elif sys.argv[1] == "list":
        list_workouts()
    else:                             # unbekannter Befehl
       print("Usage: uv run main.py add|list")



if __name__ == "__main__":
    main()
