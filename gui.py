import chess
import chess.svg
import cairosvg
import random

board = chess.Board("r4rk1/5p2/4ppbp/3P4/p7/b2P2P1/2qNQPBP/1R3RK1 w - - 1 21")


import pygame

pygame.init()

color = (255,255,255)
position = (0,0)

# CREATING screen
screen = pygame.display.set_mode((400, 400), 
                                 pygame.RESIZABLE)


# TITLE OF screen
pygame.display.set_caption("Chess Board")

highlightedSqaure = None
startSquare = None
endSquare = None

exit = False

while not exit:
    highlightedSquares = {}

    if highlightedSqaure is not None:
        highlightedSquares[highlightedSqaure] = "#ffff0080"

    if board.is_check():
        checkedKingSquare = board.king(board.turn)
        if checkedKingSquare is not None:
            highlightedSquares[checkedKingSquare] = "#ff000080"

    cairosvg.svg2png(chess.svg.board(board=board, coordinates=False, fill=highlightedSquares), write_to="board.png")
    image = pygame.image.load("board.png")
    iamge  = pygame.transform.scale(image, (2000, 2000))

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
            button_rects.append(button_rect)

    image = pygame.image.load("board.png")
    scaledImage = pygame.transform.scale(image, (shortSide, shortSide))
    position = (board_x, board_y)
    screen.fill(color)
    screen.blit(scaledImage, dest=position)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button_rect in button_rects:
                if button_rect.collidepoint(event.pos):
                    # print("Square " + str(button_rects.index(button_rect)) +" clicked!")
                    highlightedSqaure = chess.SQUARES[button_rects.index(button_rect)]
                    if startSquare == None:
                        startSquare = highlightedSqaure
                    elif endSquare == None:
                        endSquare = highlightedSqaure
                        highlightedSqaure = None
                        move = chess.Move(from_square=startSquare, to_square=endSquare)
                        if move in board.legal_moves:
                            board.push(move)
                        else:
                            move = chess.Move(from_square=startSquare, to_square=endSquare, promotion=chess.QUEEN)
                            if move in board.legal_moves:
                                board.push(move)
                        startSquare = None
                        endSquare = None

                    # board.push(random.choice(list(board.legal_moves)))

    pygame.display.update()