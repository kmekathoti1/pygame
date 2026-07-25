import pygame
WIDTH=800
HEIGHT=600

class Nano(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("Advanced_game_devlpmt_pygame/c14/pictures_nanocillium game/nanobot1.png")
        self.image=pygame.transform.scale(self.image,(100,100))
        self.rect=self.image.get_rect()
        self.rect.centerx=WIDTH//2
        self.rect.bottom=HEIGHT
        self.velocity=15

    def update(self,event):
       
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                self.rect.x-=self.velocity
            if event.key==pygame.K_RIGHT:
                self.rect.x+=self.velocity
    # def draw(self,screen):
    #     screen.blit(self.image,self.rect)
