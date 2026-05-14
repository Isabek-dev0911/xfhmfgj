
import turtle as t
import time

screen = t.Screen()
screen.setup(600, 600)
screen.bgcolor("black")

loader = t.Turtle()
loader.hideturtle()
loader.speed(0)
loader.pensize(5)

colors = ["red", "yellow", "green", "cyan", "blue", "magenta"]

for cycle in range(3):
    for i in range(360):
        loader.pencolor(colors[i // 60 % len(colors)])
        loader.forward(1)
        loader.right(1)
    
    # Spiral effect
    loader.penup()
    loader.goto(0, 0)
    loader.pendown()

# Draw text
text = t.Turtle()
text.hideturtle()
text.penup()
text.goto(0, -200)
text.pencolor("white")
text.write("Loading Complete!", align="center", font=("Arial", 24, "bold"))

t.done()










