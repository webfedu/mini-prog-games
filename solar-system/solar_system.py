import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=1200, height=600)
screen.update()

window_w = screen.window_width()
window_h = screen.window_height()
root = screen.getcanvas().winfo_toplevel()
root.geometry(f"+{max(0, (root.winfo_screenwidth() - window_w) // 2)}+{max(0, (root.winfo_screenheight() - window_h) // 2)}")

screen.tracer(0)

sun = turtle.Turtle()
sun.shape('circle')
sun.color('yellow')
sun.shapesize(2)
sun.penup()
sun.goto(0, 0)

planets = [
    {'name': 'Mercury', 'distance': 80, 'size': 0.5, 'color': 'gray', 'speed': 4},
    {'name': 'Venus', 'distance': 120, 'size': 0.8, 'color': 'orange', 'speed': 0.5},
    {'name': 'Earth', 'distance': 170, 'size': 1, 'color': 'blue', 'speed': 2},
    {'name': 'Mars', 'distance': 220, 'size': 0.7, 'color': 'red', 'speed': 1.5},
    {'name': 'Jupiter', 'distance': 300, 'size': 3, 'color': 'brown', 'speed': 0.8},
    {'name': 'Saturn', 'distance': 380, 'size': 2.3, 'color': 'gold', 'speed': 0.6},
    {'name': 'Neptune', 'distance': 450, 'size': 1.2, 'color': 'blue', 'speed': 0.4},
]

planet_turtles = []
angles = []
moon_turtles = []
ring_turtles = []

for p in planets:
    orbit = turtle.Turtle()
    orbit.hideturtle()
    orbit.speed(0)
    orbit.color('gray')
    orbit.penup()
    orbit.goto(0, -p['distance'])
    orbit.setheading(0)
    orbit.pendown()
    orbit.circle(p['distance'])
    orbit.penup()

    planet = turtle.Turtle()
    planet.shape('circle')
    planet.color(p['color'])
    planet.shapesize(p['size'])
    planet.penup()
    planet.speed(0)

    planet_turtles.append(planet)
    angles.append(0)

    if p['name'] == 'Earth':
        moon = turtle.Turtle()
        moon.shape('circle')
        moon.color('white')
        moon.shapesize(0.35)
        moon.penup()
        moon.speed(0)
        moon_turtles.append(moon)
    else:
        moon_turtles.append(None)

    if p['name'] == 'Jupiter':
        ring = turtle.Turtle()
        ring.hideturtle()
        ring.color('lightgray')
        ring.penup()
        ring.speed(0)
        ring_turtles.append(ring)
    else:
        ring_turtles.append(None)

screen.update()


def animate():
    for i, p in enumerate(planets):
        angles[i] += p['speed']
        x = math.cos(math.radians(angles[i])) * p['distance']
        y = math.sin(math.radians(angles[i])) * p['distance']
        planet_turtles[i].goto(x, y)

        if ring_turtles[i] is not None:
            ring_turtles[i].clear()
            ring_turtles[i].penup()
            ring_turtles[i].goto(x, y)
            ring_turtles[i].setheading(90)
            ring_turtles[i].pendown()
            ring_turtles[i].width(2)
            ring_turtles[i].color('lightgray')
            ring_turtles[i].circle(22, 360, 100)
            ring_turtles[i].penup()

        if p['name'] == 'Earth':
            moon_angle = angles[i] * 2.5
            moon_x = x + math.cos(math.radians(moon_angle)) * 30
            moon_y = y + math.sin(math.radians(moon_angle)) * 30
            moon_turtles[i].goto(moon_x, moon_y)

    screen.update()
    screen.ontimer(animate, 30)


animate()
screen.mainloop()