import chess
import pgnSave  
import engine
import time
import eval

board = chess.Board()


longestMoveTime = 0

moveCount = 0
moveTimeTotal = 0

whiteExtraDepth = 1
blackExtraDepth = 1


running = True
while running:
    if board.is_game_over():
        if board.is_checkmate():
            print("Checkmate")
        else:
            print("Draw")
        running = False
    else:
        print("Move " + str(board.fullmove_number) + " - " + ("White" if board.turn else "Black"))
        print("Legal Moves = " + str(len(list(board.legal_moves))))
        print("Pieces = " + str(len(board.piece_map())))
        startTime = time.time()
        if board.turn:
            board = engine.makeMove(board, extraDepth=whiteExtraDepth)
        else:
            board = engine.makeMove(board, extraDepth=blackExtraDepth)
        endTime = time.time()
        moveTimeTotal += endTime-startTime
        moveCount += 1
        if endTime-startTime > longestMoveTime: longestMoveTime = endTime-startTime
        print("Time To Move = ~" + str(int(endTime-startTime)) + "s")
        
        prevMove = board.pop()
        print("Chosen Move = " + board.san(prevMove))
        board.push(prevMove)
        
        print("Board Eval = " + str(eval.eval(board)))
        
        pgnSave.pgnSave(board, None)     
        
        print("\n")

print(board)

print("Longest Move Time = " + str(longestMoveTime) + "s")
print("Average Move Time = " + str(moveTimeTotal/moveCount) + "s")

pgnSave.pgnSave(board)