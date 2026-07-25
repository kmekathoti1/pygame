import pygame
from nano_bot import Nano


pygame.init()

WIDTH=800
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Nanocillium")
nano_group=pygame.sprite.Group()
nano=Nano()
nano_group.add(nano)

running=True
clock=pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    nano_group.update(event)

    screen.fill("black")
    nano_group.draw(screen)
    pygame.display.flip()

    clock.tick(30)

pygame.quit()