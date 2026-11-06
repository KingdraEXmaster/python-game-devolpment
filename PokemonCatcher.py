import pgzrun
import random
WIDTH=600
HIEGHT=400
l1=["1","2","3","4","5","6","7"]
posi=0
current=Actor(l1[posi])
current.pos=(300,300)

def draw():
    screen.fill("Black")
    screen.draw.text("Click anywhere to change picture",(20,20),fontsize=30,color="White")
    current.draw()

def on_mouse_down(pos):
    global posi
    posi=(posi+1)%len(l1)
    current.image=l1[posi]

pgzrun.go()