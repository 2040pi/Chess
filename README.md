# Chess Engine
A simple chess engine written in Python.

You can play it in three ways:
1. Any UCI compatible GUI using [`uci.py`](docs/uci.md)
2. My custom GUI written using PyGame in [`gui.py`](docs/gui.md)
3. A simple CLI interface in [`cli.py`](docs/cli.md)

You can also get it to play against itself in a test mode using [`main.py`](docs/main.md)


All instructions below are for **Linux** using the **Bash** shell. Commands may vary for other shells and operating systems.

## Installation
1. Create and activate a virtual environment
```sh
python -m venv .venv
source .venv/bin/activate
```
2. Install requirements from `requirements.txt`
```sh
pip install -r requirements.txt
```
3. Test that the engine runs using `main.py`
```sh
python main.py
```

## Usage
### With UCI
The UCI interface allows the engine to be added to any chess GUI that uses the UCI interface.
More information can be found in [uci.md](docs/uci.md)

### With a custom PyGame GUI
Note that the human player can only promote their pawn to a queen. Issue [#25](https://github.com/2040pi/Chess/issues/25) has been opened to resolve this problem.
More information can be found in [gui.md](docs/gui.md)

### In the terminal
You can play the engine in the terminal using `cli.py`.
I recommend using this with a physical board or an online analysis board.
More information and instructions on how to input moves can be found in [cli.md](docs/cli.md)

## Documentation Index
All documenation for this project is in the [docs](docs) folder. A full index of all files is below.
- [README](README.md)
- [attackedSquares](docs/attackedSquares.md)
- [cli](docs/cli.md)
- [engine](docs/engine.md)
- [eval](docs/eval.md)
- [gui](docs/gui.md)
- [main](docs/main.md)
- [minimax](docs/minimax.md)
- [pgnSave](docs/pgnSave.md)
- [preorderMoves](docs/minimax.md)
- [tables](docs/tables.md)
- [uci](docs/uci.md)