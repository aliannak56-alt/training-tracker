# Training Tracker

A small Python program for saving gym workouts from the terminal.
You can add workouts, list them, filter them by exercise and see the total volume per exercise.

## Usage

```
uv run main.py add               # save a new workout
uv run main.py list              # show all workouts
uv run main.py filter bench      # show only one exercise
uv run main.py summary           # total volume per exercise (weight x reps)
uv run main.py count             # number of saved workouts
```

Example:

```
$ uv run main.py list
2026-12-28  bench  72.5 kg x 8
2026-12-28  squat  90.0 kg x 5

$ uv run main.py summary
bench: 580.0 kg
squat: 450.0 kg
```

## Good to know

- Workouts are saved in `data/workouts.json`, so they are still there after a restart.
- Invalid input (text instead of numbers, negative values, empty names) is asked again.
- If the data file is damaged, the program keeps it as a `.bak` copy and starts a new one.
- Weights can be typed with a comma or a point (`72,5` or `72.5`).

## Files

- `main.py`: reads the command and talks to the user
- `models.py`: the `Workout` dataclass
- `stats.py`: calculates volumes and filters workouts
- `storage.py`: loads and saves the JSON file
- `helpers.py`: checks and converts numbers
- `tests/`: automatic tests

## Tests

```
uv run pytest
```

## What I learned

A lot in this project was new for me: splitting a program into modules, terminal
commands with `sys.argv`, saving data as JSON and working with Git step by step.
