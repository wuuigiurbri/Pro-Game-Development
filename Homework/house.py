import pygame

pygame.init()

WIDTH= 500
HEIGHT= 500

screen= pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("My House")

while True:
    screen.fill("white")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.draw.rect(screen, "indianred", (135,190, 230, 230))
    pygame.draw.polygon(screen,"goldenrod", ((115,195),(385,195), (355,95), (145,95)))
    pygame.draw.rect(screen,"grey",(220, 320, 60, 100))
    pygame.draw.circle(screen,"purple", (270, 370), 8)
    pygame.draw.rect(screen,"green",(155, 215, 25, 25))
    pygame.draw.rect(screen,"green",(320, 215, 25, 25))
    pygame.draw.rect(screen,"skyblue",(180, 215, 25, 25))
    pygame.draw.rect(screen,"skyblue",(295, 215, 25, 25))
    pygame.draw.rect(screen,"yellow",(155, 240, 25, 25))
    pygame.draw.rect(screen,"yellow",(320, 240, 25, 25))
    pygame.draw.rect(screen,"pink",(180, 240, 25, 25))
    pygame.draw.rect(screen,"pink",(295, 240, 25, 25))
    pygame.display.update()