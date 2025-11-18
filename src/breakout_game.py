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


