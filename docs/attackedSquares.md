# `attackedSqaures.py`
This file contains two helper functions; `attackedSqaures()` and `weightedAttackedSquaresSum()`

## `attacked_squares()`
This function takes in the board and a colour and returns a `chess.SquareSet` that shows all the squares attacked by the pieces of that colour.

## `weightedAttackedSquaresSum()`
This function uses the `attacked_squares()` function but weights it to prioritise better squares. It uses `tables.attackedSquaresValues` to get these values. 

Issue [#29](https://github.com/2040pi/Chess/issues/29) is open to make this funcion better at evaluating.