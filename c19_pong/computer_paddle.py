import pygame

class ComputerPaddle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image=pygame.Surface((20,100))
        self.image.fill("white")
        self.rect=self.image.get_rect()
        self.rect.center=(770,300)
        self.velocity=8
        self.score=0

    def move(self,ball):
        self.rect.y=ball.rect.centery