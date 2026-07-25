import pygame
import random

pygame.init()
WIDTH=800
HEIGHT=600


screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("classic snake game")

gameloop=True
SNAKE_SIZE=20
APPLE_SIZE=20

snake_x=400
snake_y=300
snake_dx=0
snake_dy=0
apple_x=100
apple_y=100
SPEED=1
# draw snake and apple
snake_head=pygame.draw.rect(screen,"purple",(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
print('one',(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
apple=pygame.draw.rect(screen,"red",(apple_x,apple_y,APPLE_SIZE,APPLE_SIZE))

# frames per second
FPS=15
 #Limits the game to 20 frames per second (FPS).
# The game loop runs at most 20 times every second.

# score
score=0
clock=pygame.time.Clock() #This creates a Clock object that helps control how fast your game runs.
# Without a clock, the game loop would run as fast as your computer allows, making the game too fast.


# loading sound
apple_crunch_sound=pygame.mixer.Sound("Advanced_game_devlpmt_pygame/apple_crunch.mp3")

snake_body=[]
# score
font=pygame.font.SysFont("Arial",30)
score_text=font.render("Score"+str(score),True,"blue")
score_rect=score_text.get_rect() #get_rect() is a Pygame method that creates a rectangle (Rect object) around an image or text surface.
# print(score_rect)
score_rect.topleft=(0,0) #topleft is a property of a Pygame Rect object that represents the top-left corner of the rectangle.

# game over
game_over=pygame.font.SysFont("Ariel",30)
game_over_text=game_over.render("GAME OVER!",True,"red")
gameover_rect=game_over_text.get_rect()
gameover_rect.center=(400,300)
gameover_var=False

while gameloop:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            gameloop=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP and snake_dy==0:
                snake_dy=-SPEED*SNAKE_SIZE
                snake_dx=0
            if event.key==pygame.K_DOWN and snake_dy==0:
                snake_dy=SPEED*SNAKE_SIZE
                snake_dx=0
            if event.key==pygame.K_RIGHT and snake_dx==0:
                snake_dx=SPEED*SNAKE_SIZE
                snake_dy=0
            if event.key==pygame.K_LEFT and snake_dx==0:
                snake_dx=-SPEED*SNAKE_SIZE
                snake_dy=0
# insert current head position at start
    snake_body.insert(0,(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
    

    
    # # remove the last element to maintain length
    snake_body.pop()
    

    # if a key is pressed snake updates to that direction
    snake_x=snake_x+snake_dx
    snake_y=snake_y+snake_dy
    
# show game over when it touches corners
    if snake_head.left<0 or snake_head.right>WIDTH or snake_head.top<0 or snake_head.bottom>HEIGHT or (snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE) in snake_body: #which means the snake has run into its own body.
        screen.blit(game_over_text,gameover_rect) #blit() stands for Block Image Transfer. It is used in Pygame to draw one surface onto another surface. Most commonly, you use it to draw images or text onto the game window.
        gameover_var=True
        pygame.display.update()

    if gameover_var:
        screen.fill("yellow")
        screen.blit(game_over_text,gameover_rect)
        pygame.display.update()
        pygame.time.delay(2000)
        gameloop=False

    # check collision
    if apple.colliderect(snake_head):
        apple_crunch_sound.play()
        # place apple at new random position
        apple_x=random.randint(20,780)
        apple_y=random.randint(20,580)
        # adding the current head
       

        snake_body.append((snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
        print("list after appending",snake_body)
        score+=1
        pygame.display.update()

            
    screen.fill("yellow")
    # we need score to continuusly update to new numbers
    score_text=font.render("Score"+str(score),True,"blue")

    # screen.blit(score_text,(50,50))
    screen.blit(score_text,score_rect)


    for part in snake_body:
        pygame.draw.rect(screen,"green",part)

    snake_head=pygame.draw.rect(screen,"black",(snake_x,snake_y,SNAKE_SIZE,SNAKE_SIZE))
    apple=pygame.draw.rect(screen,"red",(apple_x,apple_y,APPLE_SIZE,APPLE_SIZE))
    

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()