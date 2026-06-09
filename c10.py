import pygame

pygame.init()

screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("classic snake game")

running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    screen.fill("green")

    snake=pygame.draw.rect(screen,"purple",(400,300,20,20))
    pygame.display.flip()

pygame.quit()