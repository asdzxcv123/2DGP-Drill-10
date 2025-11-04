from pico2d import *
import game_framework
import game_world

from bird import Bird

bird=None

def handle_events():
    global running
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()

    pass

def init():
    global bird
    global running
    running = True
    bird=[Bird() for i in range(10)]
    game_world.add_objects(bird,1)

    pass

def update():
    game_world.update()
    pass

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()
    pass

def finish():
    game_world.clear()
    pass

def pause(): pass
def resume(): pass
