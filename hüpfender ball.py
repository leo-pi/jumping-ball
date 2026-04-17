from turtle import *
import time



g = -9.81*0.0001       # erdbeschleunigung
x, y = -150, 100# startposition
vx, vy = 0.1,0.1  #startgeschwindigkeit

setup(600,500)  #leinwand
tracer(0)       #verhindert flackern

ball = Turtle(shape='circle')
ball.shapesize(1)               #grösse des balls
ball.penup()                    #entfernt den schweif

up()            #stift anheben
goto(-200,-200) #position stift linke untere ecke
down()          #stift aktivieren
forward(600)    #rahmen zeichnen
left(90)
forward(400)
left(90)
forward(600)
left(90)
forward(400)
left(90)

while True:
    vy = vy+g
    x = x+vx
    y = y+vy
    if (y<=-200 or y>=200): #kollision obere und untere wand
        vy*=-1
    if (x<=-200 or x>=400): #kollision linke und rechte wand
        vx*=-1
    ball.goto(x, y) #ortsanweisung für den ball
    update()