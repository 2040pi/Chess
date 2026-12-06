# `engine.py`
This file contains the main brains of the engine.

It first checks if there is only one move and if there is, returns that.
Then it picks a depth based on the number of legal moves and the number of pieces on the board.
Then it finds the best move using `minimax.py`