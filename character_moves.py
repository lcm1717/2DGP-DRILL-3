from pico2d import *

open_canvas()
boy= load_image('character.png')

def move_top():
    print('Moving top')
    for x in range(0,750, 5):
        draw_boy(x,550)
    pass

def move_right():
    print('Moving right')
    for y in range(750, 0, -5):
        draw_boy(750,y)
    pass

def move_bottom():
    print('Moving bottom')
    for x in range(750,0, -5):
        draw_boy(x,50)
    pass

def move_left():
    print('Moving left')
    for y in range(0,600,5):
        draw_boy(50,y)
    pass

def move_rectangle():
    print("Moving rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass

def move_circle():
    print("Moving circle")
    r=200
    for deg in range(0, 360):
        x= r * math.cos(math.radians(deg))+400
        y= r * math.sin(math.radians(deg))+300
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


def move_triangle():
    print("Moving triangle")
    for x in range(150, 650, 5):
        draw_boy(x, 150)
    tri_a, tri_b = 650, 150
    for i in range(20):
        tri_a += -10
        tri_b += 8
        draw_boy(tri_a, tri_b)
    for i in range(20):
        tri_a += -10
        tri_b += -8
        draw_boy(tri_a, tri_b)
    pass


while True:
    move_rectangle()
    move_triangle()
    move_circle()
    break
    pass


close_canvas()
