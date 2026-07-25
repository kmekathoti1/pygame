import pygame
import random
from bacteria_laser import BacteriaLaser

WIDTH=1200
HEIGHT=700

class Bacteria(pygame.sprite.Sprite):
    """A class to model an enemy alien"""
    
    def __init__(self, x, y, velocity, laser_group,bacteria_group):
        """Initialize the alien"""
        super().__init__()
        self.image = pygame.image.load("Advanced_game_devlpmt_pygame/c16_nano/pictures_nanocillium game/bacteria.png")
        new_size = (40, 40) 
        self.image = pygame.transform.scale(self.image, new_size)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.direction = 1
        self.velocity = velocity
        self.laser_group = laser_group
        self.bacteria_group=bacteria_group

        
    def update(self):
        """Update the alien"""
        self.rect.x += self.direction*self.velocity
        if self.rect.right>=WIDTH or self.rect.left<=0:
            for bacteria in self.bacteria_group:
                bacteria.direction*=-1
                bacteria.rect.y+=20
        #Randomly fires a laser
        if random.randint(0, 1000) > 999 and len(self.laser_group) < 3:
            
            self.fire()

    def fire(self):
        """Fire a laser"""
        BacteriaLaser(self.rect.centerx, self.rect.bottom, self.laser_group)

   