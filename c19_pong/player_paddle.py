import pygame

class PlayePaddle(pygame.sprite.Sprite):
    def __init__(self,is_player=True):
        super().__init__()

        self.image=pygame.Surface((20,100))
        self.image.fill("white")
        self.rect=self.image.get_rect()
        self.rect.center=(30,300)
        self.velocity=8
        self.score=0

    def move(self,event):
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP and self.rect.top>0:
                self.rect.y-=self.velocity
            if event.key==pygame.K_DOWN and self.rect.bottom<600:
                self.rect.y+=self.velocity
