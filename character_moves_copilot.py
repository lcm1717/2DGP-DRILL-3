from pico2d import *
import math

open_canvas()

boy= load_image('character.png')
grass = load_image('grass.png')

def draw_scene(x, y):
    clear_canvas()
    grass.draw(400, 30)
    boy.draw(x, y)
    update_canvas()
    delay(0.01)

def move_rectangle():

    for x in range(50, 750 + 1, 5):
        draw_scene(x, 90)

    for y in range(90, 550 + 1, 5):
        draw_scene(750, y)

    for x in range(750, 50 - 1, -5):
        draw_scene(x, 550)

    for y in range(550, 90 - 1, -5):
        draw_scene(50, y)

def move_triangle():
    cx, cy, r = 400, 300, 200
    points = []
    for i in range(3):
        angle = math.radians(90 + i * 120)
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        points.append((x, y))

    for i in range(3):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % 3]
        for t in range(0, 101):
            x = x1 + (x2 - x1) * t / 100
            y = y1 + (y2 - y1) * t / 100
            draw_scene(x, y)

def move_circle():
    cx, cy, r = 400, 300, 210
    for deg in range(0, 360, 2):
        rad = math.radians(deg)
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        draw_scene(x, y)

while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()
