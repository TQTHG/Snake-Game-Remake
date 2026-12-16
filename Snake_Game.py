import pygame , random

fps = 60
clock = pygame.time.Clock()
game_state = "MENU"
running = True
x,y = 0,0

#Color
red = (255,0,0)
blue = (0,0,255)
green = (0,255,0)
white = (255,255,255)
black = (0,0,0)

#Screen
width = 800
height = 600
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

class Apple:
    def __init__(self):
        self.cell_size = 20
        self.width = cell_size
        self.height = cell_size
        self.cols = width // self.width
        self.rows = height // self.height        
        self.apple_x = random.randint(0,self.cols-2)
        self.apple_y = random.randint(0,self.rows-2)
        self.apple_color = red

    def draw(self,screen):
        pixel_apple_x = self.apple_x * self.width
        pixel_apple_y = self.apple_y * self.height
        pygame.draw.rect(screen,self.apple_color,
                        (pixel_apple_x,pixel_apple_y,self.width,self.height))
apple = Apple()
class Snake:
    def __init__(self,width,height):
        self.cell_size = 20
        self.width = cell_size
        self.height = cell_size
        self.snake_x = 0
        self.snake_y = 0
        self.snake_color = green
        self.snake_pos = [(self.snake_x,self.snake_y)]
        self.is_dead = False
        self.direction = "RIGHT"
        self.frame_count = 0
        self.cols = width // self.width
        self.rows = height // self.height
        self.score = 0
        self.score_font = pygame.font.SysFont(None,30)
        
    def  update(self,apple):
        self.keys = pygame.key.get_pressed()
        if self.keys[pygame.K_d] or self.keys[pygame.K_RIGHT]:
            if self.direction != "LEFT":
                self.direction = "RIGHT"
        if self.keys[pygame.K_w] or self.keys[pygame.K_UP]:
            if self.direction != "DOWN":
                self.direction = "UP"
        if self.keys[pygame.K_a] or self.keys[pygame.K_LEFT]:
            if self.direction != "RIGHT":
               self. direction = "LEFT"
        if self.keys[pygame.K_s] or self.keys[pygame.K_DOWN]:
            if self.direction != "UP":
                self.direction = "DOWN"

        self.frame_count += 1
        if self.frame_count == 5:
            if self.direction == "RIGHT":
                self.snake_x += 1
            elif self.direction == "UP":
                self.snake_y -= 1
            elif self.direction == "LEFT":
                self.snake_x -= 1
            elif self.direction == "DOWN":
                self.snake_y += 1
            self.frame_count = 0
            self. snake_pos.insert(0,(self.snake_x,self.snake_y))

            if (self.snake_x,self.snake_y) == (apple.apple_x,apple.apple_y):

                apple.apple_x = random.randint(0,self.cols - 2)
                apple.apple_y = random.randint(0,self.rows - 2)
                self.score += 1
                pass
            else:
                self.snake_pos.pop()

        if self.snake_x >= self.cols:
            self.snake_x = 0
        if self.snake_x <= -1:
            self.snake_x = self.cols - 1
        if self.snake_y >= self.rows - 1:
            self.snake_y = 0
        if self.snake_y <= -1:
            self.snake_y = self.rows - 1

        #Check Dead
        if self.snake_pos[0] in self.snake_pos[1:]:
            self.is_dead = True
            print("DEAD")
        else:
            self.is_dead = False

    def draw(self,screen):
        for body_x , body_y in self.snake_pos :
                    pixel_x = body_x * self.width
                    pixel_y = body_y * self.height
                    pygame.draw.rect(screen,self.snake_color,
                                     (pixel_x,pixel_y,self.width,self.height))
                    score_text = self.score_font.render(f"Score: {self.score}" , True , white )
                    screen.blit(score_text,(10,10))       
snake = Snake(width,height)

while running:
    for event in pygame.event.get():

        if  event.type == pygame.QUIT:
            running = False

    screen.fill(black)

    snake.update(apple)
    snake.draw(screen)
    apple.draw(screen)

    clock.tick(fps)
    pygame.display.update()
pygame.quit()