import pygame

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image=pygame.Surface((20,20))
        self.image.fill("white")
        self.rect=self.image.get_rect()
        self.rect.center=(400,300)
        self.velocity_x=3
        self.velocity_y=3
        
    def move(self):
        self.rect.x+=self.velocity_x
        self.rect.y+=self.velocity_y

# ball bounce off top n bottom walls
        if self.rect.top<=0 or self.rect.bottom>=600:
            self.velocity_y*=-1
        