from pico2d import *
from math import *

open_canvas()

# fill here
character = load_image('character.png')
grass = load_image('grass.png')
x = 30
y = 90
while 1:

    clear_canvas_now()

    grass.draw_now(400, 30)

    if x <= 770 and y == 90:
        x += 2
    if x == 770 and y <= 550:
        y += 2
    if x >= 30 and y == 550:
        x -= 2
    if x == 30 and y >= 90:
        y -= 2

    character.draw_now(x, y)

    delay(0.001)


close_canvas()
