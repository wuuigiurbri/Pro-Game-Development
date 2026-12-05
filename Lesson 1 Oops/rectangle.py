import pygame

pygame.init()

WIDTH= 500
HEIGHT= 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))

class Rect:
    def __init__(self,x,y,w,h,color):
        self.x= x
        self.y= y
        self.w= w
        self.h= h
        self.color= color
        self.screen= screen
        self.dim= (self.x,self.y,self.w,self.h)

    def draw(self):
        pygame.draw.rect(self.screen,self.color,self.dim)

red_rect= Rect(92,83,87,192,"red")
blue_rect= Rect(112,103,87,192,"blue")
green_rect= Rect(132,123,87,192,"green")
purple_rect= Rect(152,143,87,192,"purple")



while True:
    screen.fill("white")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    red_rect.draw()
    blue_rect.draw()
    green_rect.draw()
    purple_rect.draw()
    pygame.display.update()

