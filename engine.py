import chess
import minimax

# TODO - Add Endgame Tables

def makeMove(board: chess.Board, extraDepth:int=0):
    searcher = minimax.MiniMaxSearcher()
    legal_moves = list(board.legal_moves)

    if len(legal_moves) == 1:
        board.push(legal_moves[0])
        return board
    piece_count = board.occupied.bit_count()
    if piece_count <= 8 and len(legal_moves) <= 12:
        depth = 7+extraDepth
    elif piece_count <= 12 and len(legal_moves) <= 18:
        depth = 5+extraDepth
    elif piece_count <= 16 and len(legal_moves) <= 24:
        depth = 4+extraDepth
    else:
        # If the depth goes above 3 it is way too slow
        depth = 3+extraDepth

    searcher.depth = depth
    bestMove = searcher.get_best_move(board)

    board.push(bestMove)
    return board

