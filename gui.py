import chess
import chess.svg
import cairosvg
import engine
import random
import pygame
import pgnSave


board = chess.Board()

pygame.init()

computerPlayer = random.choice([True, False])
boardOrientation = chess.BLACK if computerPlayer == chess.WHITE else chess.WHITE

# CREATING screen
screen = pygame.display.set_mode((400, 400), pygame.RESIZABLE)

# TITLE OF screen
if board.turn == computerPlayer:
    pygame.display.set_caption("Computer's Turn")
else:
    pygame.display.set_caption("Your Turn")

highlightedSqaure = None
startSquare = None
endSquare = None

exit = False

while not exit:
    highlightedSquares = {}

    if board.is_check():
        checkedKingSquare = board.king(board.turn)
        if checkedKingSquare is not None:
            highlightedSquares[checkedKingSquare] = "#ff000033"

    if highlightedSqaure is not None:
            highlightedSquares[highlightedSqaure] = "#ffff0033"

    if board.ply() >= 1:
        prevMove = board.peek()
        # if prevMove is not None:
        highlightedSquares[prevMove.from_square] = "#0436ff33"
        highlightedSquares[prevMove.to_square] = "#0436ff33"

    # cairosvg.svg2png(chess.svg.board(board=board, coordinates=False, fill=highlightedSquares), write_to="board.png")
    # image = pygame.image.load("board.png")
    # iamge  = pygame.transform.scale(image, (2000, 2000))

    w, h = pygame.display.get_surface().get_size()
    shortSide = min(w, h)
    buttonSize = shortSide // 8
    board_x = (w - shortSide) // 2
    board_y = (h - shortSide) // 2

    button_rects = []
    for i in reversed(range(8)):
        for j in range(8):
            button_rect = pygame.Rect(
                board_x + buttonSize * j,
                board_y + buttonSize * i,
                buttonSize,
                buttonSize,
            )
            if boardOrientation == chess.WHITE:
                square = chess.square(j, 7 - i)
            else:
                square = chess.square(7 - j, i)
            button_rects.append((button_rect, square))

    cairosvg.svg2png(chess.svg.board(board=board, orientation=boardOrientation, coordinates=False, fill=highlightedSquares), write_to="board.png", output_height=shortSide)
    image = pygame.image.load("board.png")
    scaledImage = pygame.transform.scale(image, (shortSide, shortSide))
    position = (board_x, board_y)
    screen.fill((255,255,255))
    screen.blit(scaledImage, dest=position)

    pygame.display.flip()

    if computerPlayer == board.turn:
        if not board.is_game_over():
            engine.makeMove(board)
            pygame.display.set_caption("Your Turn")
            pgnSave.pgnSave(board, not computerPlayer)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        if board.turn != computerPlayer:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for button_rect, square in button_rects:
                    if button_rect.collidepoint(event.pos):
                        # print("Square " + str(button_rects.index(button_rect)) +" clicked!")
                        highlightedSqaure = square
                        if startSquare == None:
                            startSquare = highlightedSqaure
                        elif endSquare == None:
                            endSquare = highlightedSqaure
                            highlightedSqaure = None
                            move = chess.Move(from_square=startSquare, to_square=endSquare)
                            if move in board.legal_moves:
                                board.push(move)
                                pygame.display.set_caption("Computer's Turn")
                                pgnSave.pgnSave(board, not computerPlayer)
                                # print(move)
                                
                            else:
                                move = chess.Move(from_square=startSquare, to_square=endSquare, promotion=chess.QUEEN)
                                if move in board.legal_moves:
                                    board.push(move)
                                    pygame.display.set_caption("Computer's Turn")
                                    pgnSave.pgnSave(board, not computerPlayer)
                                    # print(move)

                            startSquare = None
                            endSquare = None

        if board.is_checkmate():
            pygame.display.set_caption("Checkmate")
        elif board.is_game_over():
            pygame.display.set_caption("Draw")

                    # board.push(random.choice(list(board.legal_moves)))

    pygame.display.update()