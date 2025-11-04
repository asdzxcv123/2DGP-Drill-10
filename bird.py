from pico2d import *
import game_framework
import random

TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 5

PIXEL_PER_METER = (10.0 / 0.2)
RUN_SPEED_KMPH = 10.0
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

class Bird:
    Image=None
    def __init__(self):
        if(Bird.Image==None):
            Bird.Image=load_image('bird_animation.png')
        self.x=random.randint(100,1500)
        self.y=300
        self.face_dir=1
        self.frame_x=random.randint(0,3)
        self.frame_y=random.randint(0,2)
        pass

    def update(self):
        if(self.x<25):
            self.face_dir=1
        if(self.x>1600-25):
            self.face_dir=-1
        self.x+=RUN_SPEED_PPS*game_framework.frame_time*self.face_dir

        frame_before = int(self.frame_x)
        if (self.frame_y > 0):
            self.frame_x = (self.frame_x + ACTION_PER_TIME*FRAMES_PER_ACTION*game_framework.frame_time) % 5

            if frame_before>int(self.frame_x):
                self.frame_y -= 1
        else:
            self.frame_x = (self.frame_x + ACTION_PER_TIME*FRAMES_PER_ACTION*game_framework.frame_time) % 4
            if frame_before>int(self.frame_x):
                self.frame_y = 2

        pass

    def draw(self):
        if self.face_dir == 1:
            self.Image.clip_draw(int(self.frame_x)*184, int(self.frame_y)*167, 175, 167, self.x, self.y,100,100)
        else:
            self.Image.clip_composite_draw(int(self.frame_x)*184, int(self.frame_y)*167, 175, 167, 0,'h', self.x, self.y,100,100)
        pass

