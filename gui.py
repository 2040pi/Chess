import chess
import chess.svg
import cairosvg

board = chess.Board("r4rk1/5p2/4ppbp/3P4/p7/b2P2P1/2qNQPBP/1R3RK1 w - - 1 21")
chess.svg.board()

cairosvg.svg2png(chess.svg.board(board=board, coordinates=False), write_to="board.png")


import pygame

pygame.init()

color = (255,255,255)
position = (0,0)

# CREATING screen
screen = pygame.display.set_mode((400, 400), 
                                 pygame.RESIZABLE)


# TITLE OF screen
pygame.display.set_caption("Chess Board")

image = pygame.image.load("board.png")
iamge  = pygame.transform.scale(image, (2000, 2000))

exit = False

while not exit:
    w, h = pygame.display.get_surface().get_size()
    shortSide = min(w, h)
    image = pygame.image.load("board.png")
    scaledImage = pygame.transform.scale(image, (shortSide, shortSide))
    position = ((w - shortSide) // 2, ((h - shortSide) // 2))  
    screen.fill(color)
    screen.blit(scaledImage, dest = position)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True

    pygame.display.update()