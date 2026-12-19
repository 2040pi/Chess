import chess
import tables
import attackedSquares

infinity = 99999

def eval(board: chess.Board):
    if board.is_checkmate():
        return -infinity if board.turn == chess.WHITE else infinity
    if board.is_game_over():
        return 0

    score = 0


    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            value = tables.pieceValues[piece.piece_type]
            value += tables.blendTables(piece.piece_type, piece.color, board)[square]
            if piece.color == chess.WHITE:
                score += value
            else:
                score -= value

    score += attackedSquares.weightedAttackedSquaresSum(board=board, color=chess.WHITE)*5
    score -= attackedSquares.weightedAttackedSquaresSum(board=board, color=chess.BLACK)*5

    score += board.is_check()*-20 if board.turn == chess.WHITE else board.is_check()*20
    score += -(board.occupied.bit_count() * 10) if board.turn else (board.occupied.bit_count() * 10) 
                
    return score


# import random
# randomPositions = []
# for i in range(30**3):
#     board=chess.Board()
#     moveDepth = random.randint(0, 50)
#     for move in range(moveDepth):
#         legalMoves = list(board.legal_moves)
#         if len(legalMoves) > 0:
#             board.push(random.choice(legalMoves))
#     randomPositions.append(board)


# import time
# startTime = time.time()
# for board in randomPositions:
#     eval(board)
# endTime = time.time()
# print(endTime-startTime)