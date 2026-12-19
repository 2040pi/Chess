import chess
import minimax

# TODO - Add Endgame Tables

def makeMove(board: chess.Board, extraDepth:int=0):
    legal_moves = list(board.legal_moves)

    if len(legal_moves) == 1:
        board.push(legal_moves[0])
        return board
    piece_count = len(board.piece_map())
    if piece_count <= 8 and len(legal_moves) <= 12:
        depth = 7+extraDepth
    elif piece_count <= 12 and len(legal_moves) <= 18:
        depth = 5+extraDepth
    elif piece_count <= 16 and len(legal_moves) <= 24:
        depth = 4+extraDepth
    else:
        # If the depth goes above 3 it is way too slow
        depth = 3+extraDepth


    isWhiteTurn = board.turn == chess.WHITE
    bestMove = minimax.minimax_root(depth, board, is_maximising_player=isWhiteTurn)

    board.push(bestMove)
    return board

