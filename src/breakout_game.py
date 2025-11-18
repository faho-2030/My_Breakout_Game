import random,pygame,sys

#stop_button
button_width=60
button_height=40
button_xpos=8
button_ypos=650
button_rect=pygame.Rect(button_xpos,button_ypos,button_width,button_height)


class Wall():
    def __init__(self):
        self.brickpic=pygame.image.load("../assets/images/brick.jpg").convert()
        self.brick=pygame.transform.scale_by(self.brickpic,0.3)
        self.bricka = self.brick.get_width()
        self.brickb = self.brick.get_height()

    def build_wall(self,width):
        xpos=0
        ypos=60
        adj=0
        self.brickrect=[]
        for i in range(132):
            if xpos>width:
                if adj==0:
                    adj=self.bricka/2
                else:
                    adj=0
                xpos=-adj
                ypos+=self.brickb

            rect = self.brick.get_rect().move(xpos, ypos)
            self.brickrect.append(rect)
            xpos+=self.bricka


class breakout():
    def main(self):
        max_lives=5
        bat_speed=8
        score=0
        width=900
        height=700
        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption("Breakout_Game")
        screen=pygame.display.set_mode((width,height))
        #ball
        xspeed_init=6
        yspeed_init=6
        ballpic=pygame.image.load("../assets/images/ball.png").convert_alpha
        ball_size=32
        ball=pygame.transform.smoothscale(ballpic,(ball_size,ball_size))
        ballrect=ball.get_rect(center=(width//2,400))
        #bat
        bat=pygame.image.load("../assets/images/bat.jpg").convert
        batrect=bat.get_rect()
        #lives
        heartpic=pygame.image.load("../assets/images/heart.png").convert_alpha()
        heart=pygame.transform.smoothscale(heartpic,(30,30))
        #sound
        sound=pygame.mixer.Sound("../assets/sound/Blip_1-Surround-147.wav")
        sound.set_volume(1.0)
        #wall_class
        wall=Wall()
        wall.build_wall(width)