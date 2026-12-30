"""Load and save the workout log as JSON."""
import json
from pathlib import Path
from models import Workout,workout_from_dict


def load_log(path: Path) -> list[Workout]:
    try :
        workouts = []
        data = []
        text = path.read_text(encoding="utf-8")
        data = json.loads(text) 
        for w in data:
            workouts.append(workout_from_dict(w)) 
    except FileNotFoundError:
        print("No log yet, starting a new one.")
    except json.JSONDecodeError:
        print("Log file is damaged")
        path.rename(path.with_suffix(".bak"))    
    return workouts


def save_log(log: list[Workout], path: Path) -> None:
    data = []
    for w in log:
        data.append(w.to_dict())
    text = json.dumps(data)
    path.write_text(text)
    

