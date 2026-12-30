import chess
import tables
import attackedSquares
import chess.polyglot

infinity = 99999

eval_cache = {}

def eval(board: chess.Board):
    board_hash = chess.polyglot.zobrist_hash(board)
    if board_hash in eval_cache:
        return eval_cache[board_hash]

    if board.is_game_over():
        if board.is_checkmate():
            return -infinity if board.turn == chess.WHITE else infinity
        return 0

    score = 0
    for square, piece in board.piece_map().items():
        if piece is not None:
            value = tables.pieceValues[piece.piece_type]
            value += tables.blendTables(piece.piece_type, piece.color, board)[square]
            if piece.color == chess.WHITE:
                score += value
            else:
                score -= value

    score += attackedSquares.weightedAttackedSquaresDifference(board=board)*5

    score += board.is_check()*-20 if board.turn == chess.WHITE else board.is_check()*20
    score += -(board.occupied.bit_count() * 10) if board.turn else (board.occupied.bit_count() * 10) 
                
    eval_cache[chess.polyglot.zobrist_hash(board)] = score
    return score
