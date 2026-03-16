from turtle import Turtle, Screen
from random import randint

screen = Screen()
screen.setup(width=500,height=500)
puntata = screen.textinput(title = 'Puntata', prompt = 'Scegli il colore della tartaruga:' )
colori = ['red','green','yellow','magenta','blue','purple']
position_y = [0,-30,30,-60,60,90]

turtles = []
for num in range(6):
    t = Turtle(shape='turtle')
    t.color(colori[num])
    t.penup()
    t.goto(x=-235,y=position_y[num])
    turtles.append(t)

start = True
while start: 
    for turtle in turtles:
        if turtle.xcor() > 220: #controlla il while fin quando una non vince.
            start = False
            if puntata == turtle.pencolor():
                print('Hai vito!!')
            else: 
                print('Hai perso!!!')
        turtle.forward(randint(0,10))


screen.exitonclick()