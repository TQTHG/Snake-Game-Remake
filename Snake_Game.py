import pygame , random

fps = 60
clock = pygame.time.Clock()
game_state = "MENU"
frame_count = 0
running = True

#Color
red = (255,0,0)
blue = (0,0,255)
green = (0,255,0)
white = (255,255,255)
black = (0,0,0)

#Screen
width = 1280
height = 720
cell_size = 20

# Menu screen
game_name = "SNAKE GAME"
start = "Start Game"
quit = "Quit Game"

# Dead screen
dead_title = "YOU ARE DEAD"
restart = "Restart Game"
back_menu = "Go Back To Menu"

pygame.init()
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Snake Game")

Sysfont = pygame.font.SysFont(None,50)

while running:
    for event in pygame.event.get():

        if  event.type == pygame.QUIT:
            running = False

    clock.tick(fps)
    pygame.display.update()
pygame.quit()