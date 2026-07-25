import pygame
from player_paddle import PlayePaddle
from computer_paddle import ComputerPaddle
from ball import Ball


pygame.init()

WINDOW_WIDTH=800
WINDOW_HEIGHT=600
screen=pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pygame.display.set_caption("Pong Game")

FPS=60
clock=pygame.time.Clock()

font=pygame.font.Font(None,36)
hit_sound = pygame.mixer.Sound("Advanced_game_devlpmt_pygame/c19/hit.mp3")

player_paddle=PlayePaddle(is_player=True)
computer_paddle=ComputerPaddle()
ball=Ball()

all_sprites=pygame.sprite.Group()
all_sprites.add(player_paddle,computer_paddle,ball)
game_over=False
game_on=True
while game_on:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            game_on=False
    screen.fill("black")
# create player scoretext
    player_score_text=font.render(f"Player Score:{player_paddle.score}",True,'white')
    player_score_rect=player_score_text.get_rect(topleft=(10,10))
# create computer score text
    computer_score_text=font.render(f"Computer Score : {computer_paddle.score}",True,'white')
    computer_score_rect=computer_score_text.get_rect(topright=(780,10))
# game over text
    game_over_text=font.render(f"Game Over!!!",True,'white')
    game_over_rect=game_over_text.get_rect(center=(400,300))

# score increase and ball reset for computer and player paddle
    if ball.rect.x>=800:
        player_paddle.score+=1
        ball.rect.center=(400,300)
        ball.velocity_x*=-1
    if ball.rect.x<=0:
        computer_paddle.score+=1
        ball.rect.center=(400,300)
        ball.velocity_x*=-1

# drawing paddles and ball
    all_sprites.draw(screen)
    
    # moving paddles and ball
    player_paddle.move(event)
    computer_paddle.move(ball)
    ball.move()

# ball collition with paddles
    if pygame.sprite.collide_rect(ball,player_paddle) or pygame.sprite.collide_rect(ball,computer_paddle):
        ball.velocity_x*=-1
        hit_sound.play()

# display score texts
    screen.blit(player_score_text,player_score_rect)
    screen.blit(computer_score_text,computer_score_rect)


    if computer_paddle.score==5:
        game_over=True
    if game_over:
        screen.fill("black")
        screen.blit(game_over_text,game_over_rect)
        pygame.display.update()
        pygame.time.delay(3000)
        game_on=False
    pygame.display.update()
    clock.tick(FPS)

pygame.quit()