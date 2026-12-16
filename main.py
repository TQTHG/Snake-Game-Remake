import pygame , random
import cv2
import numpy as np
import os
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

pygame.init()

dead_path = os.path.join(BASE_DIR,"assets","sounds","UGH.mp3")
dead_sound = pygame.mixer.Sound(dead_path)
dead_count = 0

rick_roll_sound_path = os.path.join(BASE_DIR,"assets","sounds","Rickroll.mp3")
rick_roll_sound = pygame.mixer.Sound(rick_roll_sound_path)
rick_count = 0

fps = 60
clock = pygame.time.Clock()
game_state = "MENU"
running = True
x,y = 0,0
mouse_click = "NO"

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

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Snake Game")

Sysfont = pygame.font.SysFont(None,50)
game_name_font = pygame.font.SysFont(None,70)
start_font = pygame.font.SysFont(None,50)
dead_title_font = pygame.font.SysFont(None,70)
restart_font = pygame.font.SysFont(None,50)
back_menu_font = pygame.font.SysFont(None,50)
quit_font = pygame.font.SysFont(None,50)
version_font = pygame.font.SysFont(None,30)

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
class VideoPlayer:
    def __init__(self, path, screen_size):
        self.cap = cv2.VideoCapture(path)

        self.width, self.height = screen_size

        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        if self.fps <= 0:
            self.fps = 30

        self.frame_delay = 1000 / self.fps
        self.last_frame_time = 0

        self.surface = None
        self.finished = False

    def update(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_frame_time >= self.frame_delay:
            ret, frame = self.cap.read()

            if not ret:
                self.finished = True
                return

            # OpenCV dùng BGR, Pygame cần RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Chuyển frame thành Surface
            frame = np.transpose(frame, (1, 0, 2))
            self.surface = pygame.surfarray.make_surface(frame)

            # Điều chỉnh kích thước video
            self.surface = pygame.transform.scale(
                self.surface,
                (self.width, self.height)
            )

            self.last_frame_time = current_time

    def draw(self, screen):
        if self.surface:
            screen.blit(self.surface, (0, 0))

    def close(self):
        self.cap.release()
rick_roll_path = os.path.join(BASE_DIR,"assets","video","Rickroll.mp4")
Rickroll = VideoPlayer(rick_roll_path,(width,height))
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

    def reset(self):
        self.snake_x = 0
        self.sanke_y  = 0
        self.score = 0
        self.snake_pos = [(0,0)]
        self.frame_count = 0
        self.is_dead = False
        self.direction = "RIGHT"
snake = Snake(width,height)

while running:
    for event in pygame.event.get():

        if  event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if mouse_click == "NO":
                mouse_click = "YES"

    if game_state == "MENU":
        screen.fill(black)
        rick_roll_sound.stop()

        dead_count = 0
        rick_count = 0

        mousepos = pygame.mouse.get_pos()

        game_name_text = game_name_font.render(game_name , True , white)
        game_name_rect = game_name_text.get_rect(center=(width / 2,height / 2 - 100))
        screen.blit(game_name_text,game_name_rect)

        start_text = start_font.render(start , True , white)
        start_rect = start_text.get_rect(center=(width / 2,height / 2 ))
        screen.blit(start_text,start_rect)

        quit_text = quit_font.render(quit , True , white)
        quit_rect = quit_text.get_rect(center=(width / 2,height / 2 + 100))
        screen.blit(quit_text,quit_rect)

        if start_rect.collidepoint(mousepos):
            start_text = start_font.render(start , True , green)
            screen.blit(start_text,start_rect)
            if mouse_click == "YES":
                game_state = "PLAY"
        
        if quit_rect.collidepoint(mousepos):
            quit_text = quit_font.render(quit , True , green)
            screen.blit(quit_text,quit_rect)
            if mouse_click == "YES":
                running = False

    elif game_state == "PLAY":
        screen.fill(black)
        mouse_click = "NO"
        rick_roll_sound.stop()

        dead_count = 0
        rick_count = 0

        rick = random.randint(0,5)

        snake.update(apple)
        snake.draw(screen)
        apple.draw(screen)
        if snake.is_dead == True:
            game_state = "DEAD"

    elif game_state == "DEAD":
        screen.fill(black)

        mousepos = pygame.mouse.get_pos()

        dead_count +=1
        if dead_count == 2 :
            dead_sound.play()

        if rick == 1:
            rick_count += 1
            if rick_count == 1:
                rick_roll_sound.play()
            Rickroll.update()
            Rickroll.draw(screen)

        dead_title_text = dead_title_font.render(dead_title , True , red)
        dead_title_rect = dead_title_text.get_rect(center=(width / 2,height / 2 - 100))
        screen.blit(dead_title_text,dead_title_rect)

        restart_text = restart_font.render(restart , True , white)
        restart_rect = restart_text.get_rect(center=(width / 2,height / 2 ))
        screen.blit(restart_text,restart_rect)

        back_menu_text = back_menu_font.render(back_menu , True , white)
        back_menu_rect = back_menu_text.get_rect(center=(width / 2, height / 2 + 100))
        screen.blit(back_menu_text,back_menu_rect)
        
        quit_text = quit_font.render(quit , True , white)
        quit_rect = quit_text.get_rect(center=(width / 2,height / 2 + 200))
        screen.blit(quit_text,quit_rect)

        if quit_rect.collidepoint(mousepos):
            quit_text = quit_font.render(quit , True , green)
            screen.blit(quit_text,quit_rect)
            if mouse_click == "YES":
                running = False

        if restart_rect.collidepoint(mousepos):
            restart_text = restart_font.render(restart , True , green)
            screen.blit(restart_text,restart_rect)
            if mouse_click == "YES":
                snake.reset()
                mouse_click = "NO"
                game_state = "PLAY"

        elif back_menu_rect.collidepoint(mousepos):
            back_menu_text = back_menu_font.render(back_menu , True , green)
            screen.blit(back_menu_text,back_menu_rect)
            if mouse_click == "YES":
                snake.reset()
                mouse_click = "NO"
                game_state = "MENU"

    clock.tick(fps)
    pygame.display.update()
pygame.quit()