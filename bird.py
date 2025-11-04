from pico2d import *
import game_framework
import random
class Bird:
    Image=None
    def __init__(self):
        if(Bird.Image==None):
            Bird.Image=load_image('bird_animation.png')
        self.x=random.randint(100,1500)
        self.y=300
        self.face_dir=1
        self.frame_x=0
        self.frame_y=0
        pass

    def update(self):
        self.x+=5
        if (self.frame_y > 0):
            self.frame_x = (self.frame_x + 1) % 5
            if self.frame_x == 0:
                self.frame_y -= 1
        else:
            self.frame_x = (self.frame_x + 1) % 4
            if self.frame_x == 0:
                self.frame_y = 2
        delay(0.01)
        pass

    def draw(self):
        if self.face_dir == 1:
            self.Image.clip_draw(int(self.frame_x * 183.6), int(self.frame_y * 168.6), 180, 167, self.x, self.y)
        pass

