from pico2d import *
import game_framework
import random
class Bird:
    Image=None
    def __init__(self):
        if(Bird.Image==None):
            Bird.Image=load_image('bird_animation.png')
        self.x=random.randint(100,700)
        self.y=300
        self.face_dir=1
        self.frame_x=0
        self.frame_y=0
        pass

    def update(self):

        pass

    def draw(self):

        pass
