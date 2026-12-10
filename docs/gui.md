# `gui.py`
This file is a PyGame GUI for the player to play against the engine.

The computer gets picked as black or white at random.

The PyGame is set up.

Highlighted squares are added to the board and then `board.svg` is used to make this into an image. `cairosvg.svg2png()` is used to turn this into a `.png` that can be displayed using PyGame.

The previous move is shown with a blue hightlight.

The selected start square is shown in yellow.

If a king is in check, the king is highlighted with a red square.

Moves are made by clicking the first sqaure and then the second.

The top bar of the PyGame window displays some info about the game such as who is to play and if a checkmate or draw has occured.
    
It needs a lot of quality of life improvements. Issues [#33](https://github.com/2040pi/Chess/issues/33) and [#25](https://github.com/2040pi/Chess/issues/25) are open to address this.