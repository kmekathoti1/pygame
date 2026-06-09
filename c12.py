import pygame
import random

pygame.init()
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
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("classic snake game")



FPS=20
clock=pygame.time.Clock()

# load sound
apple_crunch_sound=pygame.mixer.Sound("Advanced_game_devlpmt_pygame/apple_crunch.mp3")

snake_body=[]

running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
# *****************************************************************S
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
    snake_body.insert(0,(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
    snake_body.pop()
# **************************************************************E
    screen.fill("green")
    for part in snake_body:
        pygame.draw.rect(screen,"pink",part)
    snake=pygame.draw.rect(screen,"purple",(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
    apple=pygame.draw.rect(screen,"red",(apple_x,apple_y,APPLE_SIZE,APPLE_SIZE))
# *******************************************************************S
# check collision btwn snake and apple
    if apple.colliderect(snake):
        apple_x=random.randint(20,780)
        apple_y=random.randint(20,580)
        apple_crunch_sound.play()
        print(snake_x,snake_y)
        snake_body.append((snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))

   
# ****************************************************************E
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()