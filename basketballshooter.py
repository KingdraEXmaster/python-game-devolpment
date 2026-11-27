import pgzrun
import random
WIDTH=600
HEIGHT=400
posi=0
message=""
basketball=Actor("basketball")
hoop=Actor("hoop")
def draw():
    screen.fill("black")
    basketball.draw()
    hoop.draw()
    basketball.pos=(100,300)
    screen.draw.text(message,(20,20),fontsize=0,color="White")



pgzrun.go()