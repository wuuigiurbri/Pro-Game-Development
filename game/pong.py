import pygame
import random
pygame.init()

HEIGHT= 620
WIDTH= 1080

screen= pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Pong!")

font= pygame.font.SysFont("PressStart2P", 24)
win= pygame.font.SysFont("PressStart2P", 48)

class Paddle:
    def __init__(self,x,y,color):
        self.x= x
        self.y= y
        self.color= color
        self.screen= screen
        self.size= 15, 100
    def reset(self):
        self.y= HEIGHT//2
    def draw(self):
        pygame.draw.rect(self.screen, self.color, ((self.x,self.y),self.size))
    def move_up(self,m):
        if self.y > 0:
            self.y= self.y - m
            pygame.draw.rect(self.screen, self.color, ((self.x,self.y),self.size))
        else:
            self.y= 0
            pygame.draw.rect(self.screen,self.color,((self.x,self.y),self.size))
    def ai(self,m):
        if ping.y + 20 < self.y:
            self.y= self.y - m
            pygame.draw.rect(self.screen, self.color, ((self.x,self.y),self.size))
        elif ping.y - 20 > self.y:
            self.y= self.y + m
            pygame.draw.rect(self.screen, self.color, ((self.x,self.y),self.size))
    def move_down(self,m):
       if self.y < HEIGHT:
            self.y= self.y + m
            pygame.draw.rect(self.screen, self.color, ((self.x,self.y),self.size))
       else:
           self.y=HEIGHT
           pygame.draw.rect(self.screen,self.color,((self.x,self.y),self.size))        
player= Paddle(0,HEIGHT//2,"white")
opponent= Paddle(WIDTH-15,HEIGHT//2,"cornsilk")
class Ball:
    def __init__(self,x,y,r,color,dx,dy):
        self.x=x
        self.y=y
        self.r=r
        self.color= color
        self.screen= screen
        self.dx= dx
        self.dy= dy
        self.rec= pygame.Rect(self.x,self.y,self.r*2,self.r*2)
        
    def draw(self):
        pygame.draw.circle(self.screen,self.color,(self.x,self.y),self.r)
    def move(self):
        global player_score, opponent_score, player, opponent
        self.y= self.dy + self.y
        self.x= self.dx + self.x
        if self.x - self.r <= player.x + 15 and self.y - self.r <= player.y + 100 and self.y+ self.r >= player.y:
            self.dx= -self.dx
        if self.x + self.r >= opponent.x and self.y - self.r <= opponent.y + 100 and self.y+ self.r >= opponent.y:
            self.dx= -self.dx
        if self.y + self.r > HEIGHT:
            self.dy = -self.dy
        if self.y - self.r < 0:
            self.dy= -self.dy
        if self.x + self.r > WIDTH:
            player_score= player_score + 1
            self.x= WIDTH//2
            self.dx= -self.dx
        if self.x - self.r < 0:
            opponent_score= opponent_score +1
            self.x= WIDTH//2
            self.dx= -self.dx

v1= random.choice([-1,1])
v2= random.choice([-1,1])
ping= Ball(WIDTH/2,HEIGHT/2,10,"khaki1",v1,v2)

win_score=10
opponent_score=0
player_score= 0


while True:
    screen.fill("black")
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        if event.type== pygame.KEYDOWN:
            if event.key== pygame.K_r:
                opponent_score= 0
                player_score= 0
                ping.x= WIDTH//2
                ping.y= HEIGHT//2
                player.reset()
                opponent.reset()
    if opponent_score == win_score:
        screen.fill("black")
        score= win.render("Player 2 Wins!", True, "darkgoldenrod4")  
        reap= win.render("Press R to Play again", True, "orchid")   
        middle= reap.get_rect() 
        middle.centerx= WIDTH//2     
        middle.top= 100
        screen.blit(reap,middle)  
    elif player_score == win_score:
        screen.fill("black")
        score= win.render("Player 1 Wins!", True, "darkgoldenrod4")
        reap= win.render("Press R to Play again", True, "orchid")  
        middle= reap.get_rect() 
        middle.centerx= WIDTH//2     
        middle.top= 100 
        screen.blit(reap,middle)
    else:
        keys= pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            player.move_up(1.5)
        if keys[pygame.K_w]:
            opponent.move_up(1.5)
        if keys[pygame.K_DOWN]:
            player.move_down(1.5)
        if keys[pygame.K_s]:
            opponent.move_down(1.5)
        score= font.render(f"Player 1: {player_score}             Player 2: {opponent_score}", True, "gainsboro")

        for y in range(0, HEIGHT, 20):
            pygame.draw.rect(screen,"white",(WIDTH / 2 - 2, y, 4, 12))
        player.draw()
        player.ai(1.5)
        opponent.draw()
        opponent.ai(1.5)
        ping.move()
        ping.draw()
    
    center= score.get_rect()
    center.centerx= WIDTH//2
    center.top= 10
    screen.blit(score,center)
    pygame.display.update()   