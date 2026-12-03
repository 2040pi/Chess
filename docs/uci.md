# `uci.py`
This file allows the engine to connect to any UCI compatible chess GUI.

## Usage
### To setup on your system
I recommend adding this file to your PATH
```sh
chmod +x uci.py
ln -s ./uci.py ~/.local/bin/2040piChessEngine
source ~/.bashrc
```

Then you can run `2040piChessEngine` from anywhere on your system
```sh
2040piChessEngine
```
It should not output anything to the terminal.

### To add to your chess GUI
1. Open up the settings for your GUI
2. Add `2040pi Chess Engine` under engines.
3. The executable is `2040piChessEngine` or `python ~/path/to/uci.py` 