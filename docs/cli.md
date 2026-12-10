# `cli.py`
This file lets the user play against the engine in the terminal.
The user currently doesn't get told much. This will be fixed by issue [#28](https://github.com/2040pi/Chess/issues/28) 

## Instructions for Use
1. I recommend using this with either an online analysis board on [chess.com](https://chess.com/analysis) or a physical board with co-ordinates on it.
2. Enter moves in the form StartSquareEndSquare, for example `e2e4` or `f3f1`.
3. The computer will then make a move and reply in a similar way
4. To castle use the moves below. They are moving the king two squares either to the left or right

<div align="center">

|Colour|Kingside|Queenside|
|:---|:---:|:---:|
|White|e1g1|e1c1|
|Black|e8g8|e8c8|

</div>

5. To promote a pawn, add the piece letter to the end of the move. The letters are:

<div align="center">

|Piece|Letter|
|:---|:---:|
|Knight|n|
|Bishop|b|
|Rook|r|
|Queen|q|

</div>

6. The engine will tell you if the game is over.
7. A PGN (Portable Game Notation) version of your game will be available in `game.pgn`.