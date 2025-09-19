from pico2d import *
from math import *

open_canvas()

# fill here
character = load_image('character.png')
grass = load_image('grass.png')
x = 30
y = 90
circle = False
triangle = False
rectangle = True

move_to_top = True
move_to_bottom = False
move_to_start = False

while 1:

    clear_canvas_now()

    grass.draw_now(400, 30)

    if triangle == True:
        if move_to_top:
            x += 2
            y += 2
            if x >= 400:
                x, y = 400, 460
                move_to_top = False
                move_to_right = True
        elif move_to_right:
            x += 2
            y -= 2
            if x >= 770:
                x, y = 770, 90
                move_to_right = False
                move_to_start = True
        elif move_to_start:
            x -= 2
            if x <= 30:
                x = 30
                move_to_start = False
                triangle = False
                rectangle = True
                move_to_top = True



    if x <= 770 and y == 90 and rectangle == True:
        x += 2
    if x == 770 and y <= 550 and rectangle == True:
        y += 2
    if x >= 30 and y == 550 and rectangle == True:
        x -= 2
    if x == 30 and y >= 90 and rectangle == True:
        y -= 2
        circle = True
    if x == 400 and y == 90 and circle == True:
        rectangle = False
        circle = False
        for i in range(360, 0,-1):
            clear_canvas_now()
            grass.draw_now(400, 30)
            x = 400 + 200 * cos(radians(i))
            y = 300 + 200 * sin(radians(i))
            character.draw_now(x, y)
            delay(0.001)
        x = 30
        y = 90
        triangle = True

    character.draw_now(x, y)

    delay(0.001)


close_canvas()
