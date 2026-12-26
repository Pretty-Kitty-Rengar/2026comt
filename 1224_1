import turtle
t = turtle.Turtle()
t.shape("turtle")
t.pensize(1)
t.speed(0)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()

def rectangle(x, y, color, width, height):
    move(x, y)
    t.fillcolor(color)
    t.begin_fill()
    t.forward(width)
    t.left(90)
    t.forward(height)
    t.left(90)
    t.forward(width)
    t.left(90)
    t.forward(height)
    t.left(90)
    t.end_fill()
    
def triangle(x, y, color, size):
    move(x, y)
    t.fillcolor(color)
    t.begin_fill()
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.end_fill()
    
def circle(x, y, color, r):
    move(x, y)
    t.fillcolor(color)
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    
def house(x, y, body, roof, window):
    rectangle(x, y, body, 100, 120)
    triangle(x, y+120, roof, 100)
    rectangle(x+20, y+60, window, 60, 40)

def tree(x, y, body, leaf):
    rectangle(x+35, y, body, 50, 80)
    triangle(x, y+80, leaf, 120)
    triangle(x+10, y+150,leaf, 100)
    
def car(x, y, body, wheel):
    rectangle(x, y+15, body, 140, 45)
    rectangle(x+35, y+60, body, 70, 30)
    circle(x+35, y, wheel, 15)
    circle(x+105, y, wheel, 15)

rectangle(-600, -180, 'yellow', 1200, 120)
tree(-600, -50, 'orange', 'green')
house(-460, -50, 'yellow', 'red', 'blue')
house(-330, -50, 'orange', 'blue', 'yellow')
house(-200, -50, 'blue', 'purple', 'yellow')
tree(-70, -50, 'orange', 'green')
rectangle(80, -50, 'red', 100, 120)
rectangle(210, -50, 'blue', 100, 200)
rectangle(340, -50, 'purple', 100, 250)
tree(470, -50, 'orange', 'green')
car(50, -165, 'blue', 'purple')
car(-450, -165, 'red', 'purple')

t.hideturtle()
