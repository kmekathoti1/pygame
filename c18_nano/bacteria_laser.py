import pygame
WINDOW_HEIGHT=900
class BacteriaLaser(pygame.sprite.Sprite):
    """A class to model a laser fired by the bacteria"""

    def __init__(self, x, y, bullet_group):
        """Initialize the laser"""
        super().__init__()
        self.image = pygame.image.load("Advanced_game_devlpmt_pygame/c16_nano/pictures_nanocillium game/red_laser.png")
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y

        self.velocity = 10
        bullet_group.add(self)

    def update(self):
        """Update the laser"""
        self.rect.y += self.velocity

        #If the bullet is off the screen, kill it
        if self.rect.top > WINDOW_HEIGHT:
            self.kill()