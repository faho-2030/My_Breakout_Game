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

        #while
        xspeed=xspeed_init 
        yspeed=yspeed_init
        lives=max_lives
        clock=pygame.time.Clock()
        run=True
        paused=False
        batrect=batrect.move((width/2)-(batrect.width/2),height-20)
        while run:
            clock.tick(40)
            #mouse_click
            mouse_pos=pygame.mouse.get_pos()
            mouse_click=pygame.mouse.get_pressed()
            if mouse_click[0] and button_rect.collidepoint(mouse_pos):
                paused=not paused
                pygame.time.delay(200)

            #keyboard
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_LEFT:
                        batrect=batrect.move(-bat_speed,0)
                        if batrect.left<0:
                            batrect.left=0
                    if event.key==pygame.K_RIGHT:
                        batrect=batrect.move(bat_speed,0)
                        if batrect.right<width:
                            batrect.right=width
            if not paused:
                pressed=pygame.key.get_pressed()
                if pressed[pygame.K_LEFT]:
                    batrect = batrect.move(-bat_speed, 0)
                    if batrect.left < 0:
                        batrect.left = 0
                if pressed[pygame.K_RIGHT]:
                    batrect = batrect.move(bat_speed, 0)
                    if batrect.right>width:
                        batrect.right=width

            #ball movement
            ballrect=ballrect.move(xspeed,yspeed)
            if ballrect.colliderect(batrect):
                yspeed=-abs(yspeed)
                
            if ballrect.right>width or ballrect.left<0:
                xspeed=-xspeed
            if ballrect.top<0:
                yspeed=-yspeed

            #counting lives
            if ballrect.bottom>height:
                lives-=1
                xspeed=xspeed_init*random.choice([-1,1])
                yspeed=yspeed_init*random.choice([-1,1])
                ballrect.center=(width//2,400)
                #game_over
                if lives==0:
                    msg=pygame.font.Font(None,70).render("Game Ovar",True,(0,255,255))
                    msgrect=msg.get_rect()
                    msgrect=msgrect.move(width/2-(msgrect.center[0]),height/3)
                    #or
                    # msgrect.centerx = width // 2
                    # msgrect.top = height // 3
                    screen.blit(msg,msgrect)
                    pygame.display.flip()

                    #restart the game
                    while True:
                        for event in pygame.event.get():
                            if event.type==pygame.QUIT:
                                pygame.quit()
                                sys.exit()
                            if event.type==pygame.KEYDOWN:
                                if event.key==pygame.K_RETURN:
                                    restart=True
                        if restart:
                            screen.fill((0,0,0))
                            wall.build_wall(width)
                            lives=max_lives
                            score=0
                            ballrect.center=(width//2,400)
                            xspeed=xspeed_init * random.choice([-1, 1])
                            yspeed = yspeed_init * random.choice([-1, 1])
                            break  
            #collision between ball and wall
            index=ballrect.collidelist(wall.brickrect)
            if index !=-1:
                if ballrect.center[0]< wall.brickrect[index].left or ballrect.center[0]>wall.brickrect[index].right:
                    xspeed=-xspeed
                else:
                    yspeed=-yspeed
                sound.play(0)
                wall.brickrect[index:index+1]=[]
                score+=10
                if wall.brickrect==[]:
                    wall.build_wall(width)
                    xspeed=xspeed_init* random.choice([-1, 1])
                    yspeed=yspeed_init* random.choice([-1, 1])
                    ballrect.center=width//2,400

            #game screen
            screen.fill((0,0,0))
            for i in range(len(wall.brickrect)):
                screen.blit(wall.brick,wall.brickrect[i])
            for i in range(lives):
                screen.blit(heart,10+i*25,10)
            screen.blit(ball,ballrect)
            screen.blit(bat,batrect)
            scoretext=pygame.font.Font(None,40).render(str(score),True,(0,255,255))
            scoretextrect=scoretext.get_rect()
            scoretextrect=scoretextrect.move(width-scoretextrect.right,0)
            screen.blit(scoretext,scoretextrect)
            pygame.draw.rect(screen,(100,100,200),button_rect)
            if paused:
                pygame.draw.playgon(screen,(0,0,0),[(button_xpos+20, button_ypos+10), (button_xpos+40, button_ypos+20), (button_xpos+20, button_ypos+30)])
            else:
                pygame.draw.rect(screen, (0,0,0), (button_xpos+18, button_ypos+10, 6, 20))
                pygame.draw.rect(screen, (0,0,0), (button_xpos+36, button_ypos+10, 6, 20))
            pygame.display.flip()

br=breakout()
br.main()
                           

                 