import chess
import chess.pgn

def pgnSave(board: chess.Board):
    pgn = str(chess.pgn.Game.from_board(board))
    with open("game.pgn", "w") as f:
        f.write(pgn)