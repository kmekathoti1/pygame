import pygame
import pymunk
import pymunk.pygame_util

def create_ball(space):
    body=pymunk.Body(1,pymunk.moment_for_circle(1,0,20))
    body.position=(400,50)
    shape=pymunk.Circle(body,20)
    shape.elasticity=0.8
    space.add(body,shape)

    return body,shape


pygame.init()

WIDTH=800
HEIGHT=600
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("physics engine")
clock=pygame.time.Clock()
FPS=60

space=pymunk.Space()
space.gravity=(0,981)
draw_options=pymunk.pygame_util.DrawOptions(screen)
game_on=True

ball=create_ball(space)
while game_on:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            game_on=False
    screen.fill("black")
    space.step(1/60) #updates physics simulation
    space.debug_draw(draw_options) #draws physics objects

    

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()