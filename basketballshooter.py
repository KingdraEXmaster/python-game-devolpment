import pgzrun
import random
import time
WIDTH=600
HEIGHT=400
message=""
score=0
velocityx=0
velocityy=0
gravity=0.5
shooting=False
basketball=Actor("basketball")
hoop=Actor("hoop")
def reset():
    time.sleep(1)
    print("Satisfying Slowdown!")
    for i in range(300):
        basketball.y=basketball.y-2
    global shooting
    global velocityx
    global velocityy
    basketball.x=100
    basketball.y=300
    hoop.x=550
    hoop.y=150
    velocityx=0
    velocityy=0
    gravity=0.5
    shooting=False


def draw():
    screen.fill("black")
    basketball.draw()
    hoop.draw()
    screen.draw.text(message,(20,20),fontsize=0,color="White")
    screen.draw.text("Your current score is: "+str(score),(20,100),fontsize=0,color="White")

def on_mouse_down(pos):
    global melyyocssage
    global veityx
    global velocit
    global shooting
    if not shooting:
        velocityy=random.randint(-100,-10)
        velocityx=random.randint(10,200)
        shooting=True
        message="Shooting..."
'''    movementy=basketball.y+random.randint(1,200)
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
            message="Oh well..."'''
def update():
    global message
    global velocityx
    global velocityy
    global shooting
    global score
    oldy=basketball.y
    velocityy=velocityy+gravity
    basketball.x=basketball.x+velocityx
    basketball.y=basketball.y+velocityy
    if hoop.collidepoint((basketball.x,basketball.y)):
        message="Good Shot"
        score=score+1
        reset()
    elif basketball.x>600 or basketball.y>400:
        message="Try Again"
        reset()

    

reset()
pgzrun.go()