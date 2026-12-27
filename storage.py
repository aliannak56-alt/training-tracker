"""Load and save the workout log as JSON."""
import json
from pathlib import Path


def load_log(path: Path) -> list[dict]:
    try :
        data = []
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)  
    except FileNotFoundError:
        print("No log yet, starting a new one.")
    except json.JSONDecodeError:
        print("Log file is damaged")
        path.rename(path.with_suffix(".bak"))    
    return data


def save_log(log: list[dict], path: Path) -> None:
    text = json.dumps(log)
    path.write_text(text)
