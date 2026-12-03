import turtle

window = turtle.Screen()

turtle.speed(0)
turtle.shape("turtle")

turtle.shapesize(1)
turtle.shapesize(2)
turtle.color("violet")
turtle.pensize(1)
turtle.forward(10000)
turtle.left(180)
turtle.forward(2500)
n = 4
c = 55

turtle.goto(0, 0)

for i in range(10):
    turtle.circle(50)
    turtle.forward(2)
turtle.goto(0, 0)
for i in range(10):
    turtle.right(5)
    turtle.right(90)
    turtle.forward(c)
    turtle.right(90)
    turtle.forward(c)
    turtle.right(90)
    turtle.forward(c)
    turtle.circle(c)

window = turtle.Screen()
window.mainloop()
