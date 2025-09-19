from pico2d import *
from math import *

open_canvas()

# fill here
character = load_image('character.png')
grass = load_image('grass.png')
x = 30
y = 90
circle = False
triangle = True
while 1:

    clear_canvas_now()

    grass.draw_now(400, 30)

    if triangle == True:
        # 삼각형 이동 로직
        if x < 400 and y < 500:
            x += 2
            y += 2




    if x <= 770 and y == 90:
        x += 2
    if x == 770 and y <= 550:
        y += 2
    if x >= 30 and y == 550:
        x -= 2
    if x == 30 and y >= 90:
        y -= 2
        circle = True
    if x == 400 and y == 90 and circle == True:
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
