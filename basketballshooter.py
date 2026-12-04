import pgzrun
import random
import time
WIDTH=600
HEIGHT=400
posi=0
message=""
basketball=Actor("basketball")
hoop=Actor("hoop")
def reset():
    basketball.x=100
    basketball.y=300
    hoop.x=550
    hoop.y=200

def draw():
    screen.fill("black")
    basketball.draw()
    hoop.draw()
    screen.draw.text(message,(20,20),fontsize=0,color="White")
reset()

def on_mouse_down():
    global message
    movementy=basketball.y+random.randint(1,200)
    basketball.y=movementy
    time.sleep(1)
    movementx=basketball.x+random.randint(1,500)
    basketball.x=movementx
    time.sleep(1)
    for i in range(300):
        basketball.y=basketball.y-2
        time.sleep(0.1)
        if basketball.collidepoint(hoop):
            message="Good shot"
            reset()
        elif i==300:
            message="Oh well..."




pgzrun.go()