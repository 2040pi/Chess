import chess
import tables

def attacked_squares(board: chess.Board, color: chess.Color):
    attacked = chess.SquareSet()
    for attacker in chess.SquareSet(board.occupied_co[color]):
        attacked |= board.attacks(attacker)
    return attacked

def weightedAttackedSquaresDifference(board: chess.Board):
    whiteAttackedSquaresList = []
    blackAttackedSquaresList = []
    for i in range(64): 
        whiteAttackedSquaresList.append(0)
        blackAttackedSquaresList.append(0)

    whiteAttackedSquares = attacked_squares(board=board, color=chess.WHITE)
    blackAttackedSquares = attacked_squares(board=board, color=chess.BLACK)

    for square in whiteAttackedSquares:
        whiteAttackedSquaresList[square] += 1
    for square in blackAttackedSquares:
        blackAttackedSquaresList[square] += 1
    
    squareValues = tables.flipTable(tables.attackedSquaresValue)
    for square in range(0, 64):
        whiteAttackedSquaresList[square] *= squareValues[square]

    squareValues = tables.attackedSquaresValue
    for square in range(64):
        blackAttackedSquaresList[square] *= squareValues[square]

    attackedSquaresDifference = 0
    for square in whiteAttackedSquaresList:
        attackedSquaresDifference += square
    for square in blackAttackedSquaresList:
        attackedSquaresDifference -= square

    return attackedSquaresDifference
