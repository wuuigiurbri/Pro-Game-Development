import pygame
import random
pygame.init()

WIDTH= 1080
HEIGHT= 620

screen= pygame.display.set_mode((WIDTH,HEIGHT))
class Circles:
    def __init__(self,x,y):
        self.screen= screen
        self.x= x
        self.y= y
        colours= ["blue","red","yellow","grey","pink","brown"]
        self.c= random.choice(colours)

        
    def draw(self):
        pygame.draw.circle(screen,self.c,(self.x,self.y),15)

circles_list= []

while True:
    screen.fill("white")
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        if event.type== pygame.MOUSEBUTTONDOWN:
            x, y= pygame.mouse.get_pos()
            circ= Circles(x,y)
            circles_list.append(circ)
    for circle in circles_list:
        circle.draw()
    pygame.display.update()