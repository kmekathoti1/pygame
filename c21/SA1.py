import pygame
import pymunk
import pymunk.pygame_util

def create_ball(space):
    body=pymunk.Body(1,pymunk.moment_for_circle(1,0,20)) #a dynamic body is created with mass 1 and moment of inertia calculation
    body.position=(400,50) # ball(body's) starting position is set
    shape=pymunk.Circle(body,20) # A circular shape with a radius of 20 is created and attached to the body
    shape.elasticity=0.2 #allowing it to bounce back with 20% of its impact energy
    space.add(body,shape) #body and shape are added to the physics space for simulation.add bodies is to Define objects with mass and shape.
    return body

def create_paddle(space,angle):
    body=pymunk.Body(body_type=pymunk.Body.KINEMATIC)
    body.position=(400,550)

    length=400
    a=(-length//2,0)
    b=(length//2,0)

    shape=pymunk.Segment(body,a,b,10)
    shape.elasticity=1.0
    shape.friction=0.8
    shape.color=(150, 75, 0, 255)
    shape.body.angle=angle
    space.add(body,shape)
    return body,shape

pygame.init()

screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("Bouncing Ball")
clock=pygame.time.Clock()

# pymunk code-----------------------------
space=pymunk.Space() #space is A container where physics interactions happen. This line initializes space
space.gravity=(0,981)
draw_options=pymunk.pygame_util.DrawOptions(screen) #is used to visualize the physics objects.

ball=create_ball(space)
paddle_body,paddle=create_paddle(space,angle=0.1)
# --------------------------------------------
running=True

while running:
    screen.fill("black")
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    space.step(1/60)  # step the simulation means Update the physics world each frame at a fixed timestep of 1/60 seconds.
    space.debug_draw(draw_options)
    if event.type==pygame.KEYDOWN:
        if event.key==pygame.K_LEFT:
            paddle_body.angle-=0.02
        if event.key==pygame.K_RIGHT:
            paddle_body.angle+=0.02


    pygame.display.flip()
    clock.tick(60) 

pygame.quit()