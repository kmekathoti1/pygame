import pygame
from nano_bot import NanoBot  # Import the NanoBot class
from bacteria import Bacteria

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 1200,800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Character Movement")
# Create character instance
FPS=60
clock=pygame.time.Clock()

font=pygame.font.Font(None,36)

# Game loop
# Main game loop - Displaying Player
nanobot_laser_group = pygame.sprite.Group()

nanobot_group = pygame.sprite.Group()
nanobot = NanoBot(nanobot_laser_group)
nanobot_group.add(nanobot)

bacteria_group = pygame.sprite.Group()
bacteria_laser_group=pygame.sprite.Group()

num_rows = 5
num_cols = 11
start_x = 100
start_y = 100
spacing_x = 60  # horizontal spacing between bacteria
spacing_y = 70   # vertical spacing between rows

for row in range(num_rows):
    for col in range(num_cols):
        x = start_x + col * spacing_x
        y = start_y + row * spacing_y
        # Provide velocity (e.g., 2) and bullet_group (nanobot_laser_group)
        bacteria = Bacteria(x, y, 1, bacteria_laser_group,bacteria_group)
        bacteria_group.add(bacteria)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                nanobot.fire()

    screen.fill((0, 0, 0))  # Clear the screen before drawing

    # render text
    score_text=font.render(f"Score:{nanobot.score}",True,"white") 
    score_rect=score_text.get_rect(centerx=WIDTH//2,top=60)
    line_text=font.render(f"Lives:{nanobot.lives}",True,"white")
    line_rect=line_text.get_rect(topright=(WIDTH-20,70))

    # draw on screen
    screen.blit(score_text,score_rect)
    screen.blit(line_text,line_rect)
    pygame.draw.line(screen,"white",(0,50),(WIDTH,50),4)
    pygame.draw.line(screen,"white",(0,HEIGHT-100),(WIDTH,HEIGHT-100),4)


    # Update and draw the player
    nanobot_group.update(event)
    nanobot_group.draw(screen)

    nanobot_laser_group.update()
    nanobot_laser_group.draw(screen)

     
    bacteria_group.update()
    bacteria_group.draw(screen)

    
    bacteria_laser_group.update()
    bacteria_laser_group.draw(screen)
    
    bacteria_group.update()
    bacteria_group.draw(screen)

    if pygame.sprite.groupcollide(nanobot_laser_group,bacteria_group,True,True):
       nanobot.score+=100
    if pygame.sprite.spritecollide(nanobot,bacteria_laser_group,True):
       nanobot.lives-=1
    
    pygame.display.update()
    clock.tick(FPS)

# End the game
pygame.quit()