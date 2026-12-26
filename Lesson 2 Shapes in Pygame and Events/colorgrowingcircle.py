import pygame

pygame.init()

WIDTH= 500
HEIGHT= 500

screen= pygame.display.set_mode((WIDTH,HEIGHT))

class Circle:
    def __init__(self,color,pos,r,w):
        self.pos= pos
        self.r=r
        self.w= w
        self.color= color
        self.screen= screen

    def draw(self):
        pygame.draw.circle(self.screen, self.color ,self.pos, self.r)

    def grow(self,g):
        self.r= self.r + g
        self.draw_circle = pygame.draw.circle(self.screen,self.color,self.pos, self.r)

position= (300,300)
radius= 50
width= 2
pygame.draw.circle(screen,"red",position,radius,width)
bc= Circle("blue",position,radius+ 60,0)
yc= Circle("yellow",position, radius, 5)
gc= Circle("green",position,radius- 20,0)
rc= Circle("red",position, radius+ 40, 0)
pygame.display.update()

dots= []

while True:
    screen.fill("white")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type== pygame.MOUSEBUTTONDOWN:
            bc.draw()
            rc.draw()
            yc.draw()
            gc.draw()

        elif event.type== pygame.MOUSEBUTTONUP:
            bc.grow(20)
            rc.grow(20)
            yc.grow(20)
            gc.grow(20)

        elif event.type== pygame.MOUSEMOTION:
            posi= pygame.mouse.get_pos()
            dot= Circle("black",posi,5,0)
            dot.draw()
            dots.append(dot)

    bc.draw()
    rc.draw()
    yc.draw()
    gc.draw()
    for dot in dots:
        dot.draw()
    pygame.display.update()
        


