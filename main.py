"""Training tracker: add and list workouts from the terminal."""
import sys
from datetime import date
from pathlib import Path
from helpers import safe_float,ask_int
from storage import load_log,save_log
from stats import filter_workouts, summary_lines, volume_per_exercise
DATA_PATH = Path(__file__).parent / "data" / "workouts.json"


# a) ask_weight() -> float
def ask_weight() -> float:
    while True:
        weight = input("Weight: ")
        if safe_float(weight) is not None and safe_float(weight) > 0 :
            return safe_float(weight)
        print("Please enter a valid number.")
def  ask_exercise() -> str:
    while True:
        exercise = input("Exercise: ").strip().lower()
        if exercise != "":
            return exercise
        print("Invalid exercise")
def ask_reps() -> int:
    while True:
       reps = ask_int("Reps: ") 
       if reps > 0:
           return reps
       print("Please enter a valid number.")
    
        



        



# b) add_workout() -> None
def add_workout() -> None:
    data = load_log(DATA_PATH)
    today = date.today().isoformat()
    exercise = ask_exercise()
    weight = ask_weight()
    reps = ask_reps()
    data.append({"date": today, "exercise": exercise, "weight": weight, "reps": reps})
    save_log(data,DATA_PATH)






# STAGE 4b) print_workouts(workouts) -> None
def print_workouts(workouts: list[dict]) -> None:
   if not workouts:
           print("No workouts yet")
   else:
           for workout in workouts:
               s = f"{workout["date"]}  {workout["exercise"]}  {workout["weight"]} kg x {workout["reps"]}"
               print(s)
   


# c) list_workouts() -> None
def list_workouts() -> None:
    data = load_log(DATA_PATH)
    print_workouts(data)




def main() -> None:
    """Read the command and run the matching function."""
    DATA_PATH.parent.mkdir(exist_ok=True)      # create data/ if it is missing
    # d) your code here
    if len(sys.argv) < 2:             # kein Befehl eingegeben
        print("Usage: uv run main.py add|list|filter|summary")
    elif sys.argv[1] == "add":
        add_workout()
    elif sys.argv[1] == "list":
        list_workouts()
    # STAGE 4c) new commands here: elif ... "filter", elif ... "summary"
   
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
                




    else:                             # unbekannter Befehl
       print("Usage: uv run main.py add|list|filter|summary")



if __name__ == "__main__":
    main()
