import pygame
import random

pygame.init()
# **********************************************************S
WIDTH=800
HEIGHT=600
SNAKE_SIZE=20
APPLE_SIZE=20

snake_x=400
snake_y=300
snake_dx=0
snake_dy=0

apple_x=100
apple_y=100

speed=1
# ****************************************************************E
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("classic snake game")



# ***************************************************************S
FPS=20
clock=pygame.time.Clock()

# load sound
apple_crunch_sound=pygame.mixer.Sound("Advanced_game_devlpmt_pygame/apple_crunch.mp3")

# *****************************************************************E

running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                snake_dy=-speed*SNAKE_SIZE
                snake_dx=0
            if event.key==pygame.K_DOWN:
                snake_dy=speed*SNAKE_SIZE
                snake_dx=0
            if event.key==pygame.K_RIGHT:
                snake_dx=speed*SNAKE_SIZE
                snake_dy=0
            if event.key==pygame.K_LEFT:
                snake_dx=-speed*SNAKE_SIZE
                snake_dy=0

    snake_x=snake_x+snake_dx
    snake_y=snake_y+snake_dy
  
    screen.fill("green")

    snake=pygame.draw.rect(screen,"purple",(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
    apple=pygame.draw.rect(screen,"red",(apple_x,apple_y,APPLE_SIZE,APPLE_SIZE))
# check collision btwn snake and apple
    if apple.colliderect(snake):
        
        apple_crunch_sound.play()
        

 
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()