import chess
import pgnSave
import engine
import random

board = chess.Board()

computerTurn = random.choice([True, False])

running = True
while running:
    if board.is_game_over():
        if board.is_checkmate():
            print("Checkmate")
        else:
            print("Draw")
        running = False
    else:
        if board.turn == computerTurn:
            print("Thinking...")
            board = engine.makeMove(board) 
            prevMove = board.pop()
            print("Computer Move: " + str(prevMove))
            board.push(prevMove)
                    
        else:
            correctMoveEntered = False
            legalMoves = list(board.legal_moves)
            # print(legalMoves)
            while not correctMoveEntered:
                playerMove = input("Input your move: ")
                # playerMove = chess.Move()
                if chess.Move.from_uci(playerMove.lower()) in legalMoves:
                    correctMoveEntered = True
                    board.push(chess.Move.from_uci(playerMove.lower()))
                    print(board)
                else: print("Invalid Move")
                    

pgnSave.pgnSave(board, not computerTurn)