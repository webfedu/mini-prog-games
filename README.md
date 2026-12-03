# Mini Programs

A collection of small, independent Python projects and programming exercises.
Most graphical projects use Python's built-in Turtle module and require Tkinter.
Run commands below from this directory.

## Setup

Use Python 3 with Tkinter installed. The ISS tracker is the only program with
an external Python dependency. Install it with:

```bash
python -m pip install -r iss-tracker/requirements.txt
```

## Programs

### Turtle racing

- [`turtle-racing/turtle_race.py`](turtle-racing/turtle_race.py) — races five
  randomly moving turtles and announces the winner. Uses the image in
  `turtle-racing/assets/`.
- [`turtle-racing/random_turtle_drawing.py`](turtle-racing/random_turtle_drawing.py)
  — creates a continuously changing drawing with randomly moving turtles.

Run with `python turtle-racing/turtle_race.py` or
`python turtle-racing/random_turtle_drawing.py`.

### ISS tracker

- [`iss-tracker/iss_tracker.py`](iss-tracker/iss_tracker.py) — plots the
  International Space Station's current position on a world map.

Run with `python iss-tracker/iss_tracker.py`. Requires the dependency listed
in `iss-tracker/requirements.txt` and an internet connection. The current
update callback invokes the tracking function immediately instead of
scheduling it, so periodic updates may not work as intended.

### 100 prisoners problem

- [`hundred-prisoners-problem/simulation.py`](hundred-prisoners-problem/simulation.py)
  — an experimental simulation comparing random and cyclic box-search
  strategies. The script currently references an undefined `numbers` variable.

Run with `python hundred-prisoners-problem/simulation.py` after fixing that
reference.

### Ping-pong

- [`ping-pong/ping_pong.py`](ping-pong/ping_pong.py) — a two-player Pong-style
  game. Player one uses W/S; player two uses the Up/Down arrow keys.
- [`ping-pong/examples/turtle_drawing_demo.py`](ping-pong/examples/turtle_drawing_demo.py)
  — a Turtle graphics drawing experiment.
- [`ping-pong/exercises/even_quotient_search.py`](ping-pong/exercises/even_quotient_search.py)
  — searches odd numbers below 600 whose quotient into 600 is even.

Run an item with `python ping-pong/ping_pong.py`,
`python ping-pong/examples/turtle_drawing_demo.py`, or
`python ping-pong/exercises/even_quotient_search.py`. The game currently uses
a continuous loop that may consume significant CPU while running.

### Prisoner's Dilemma simulation

- [`prisoners-dilemma-simulation/tournament.py`](prisoners-dilemma-simulation/tournament.py)
  — simulates repeated matches between agents using different strategies. It
  expects a local `strategys` module, which is not currently present.

### Solar system

- [`solar-system/solar_system.py`](solar-system/solar_system.py) — animates
  planets orbiting the Sun, including Earth's Moon.

Run with `python solar-system/solar_system.py`.

### Tic-tac-toe

- [`tic-tac-toe/tic_tac_toe.py`](tic-tac-toe/tic_tac_toe.py) — a two-player
  Tic-tac-toe game drawn with Turtle graphics. Right-click to draw a board,
  then left-click cells to place alternating X and O marks.

Run with `python tic-tac-toe/tic_tac_toe.py`.
