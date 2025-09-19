from turtle import Turtle, Screen
from user import User
from cars import Cars
import random
import time

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

screen = Screen()
screen.colormode(255)
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
rgb = (64,64,64)
screen.bgcolor(rgb)
screen.tracer(0)
screen.addshape("rounded_red.gif")

user = User()
message = Turtle()

message.hideturtle()
message.color("white")

screen.listen()
screen.onkey(fun=user.move_up, key="w")
screen.onkey(fun=user.move_back, key="s")


def dashed_lines(y, length, dash_length, gap_length):
    line = Turtle()
    line.hideturtle()
    line.speed(0)
    line.color("white")
    line.penup()
    line.goto(-length // 2, y)
    line.setheading(0)
    line.pensize(5)

    while line.xcor() < length // 2:
        line.pendown()
        line.forward(dash_length)
        line.penup()
        line.forward(gap_length)

dashed_lines(-80, 600, 30, 30)
dashed_lines(20, 600, 30, 30)
dashed_lines(120, 600, 30, 30)

game_is_on = True
lanes = [-100, -50, 0, 50, 100]
cars_on_screen = []

spawn_delay = 20
frames_since_last_spawn = 0

while game_is_on:
    time.sleep(.05)
    screen.update()

    frames_since_last_spawn += 1
    if frames_since_last_spawn >= spawn_delay:
        car = Cars(lanes, SCREEN_WIDTH)
        cars_on_screen.append(car)
        frames_since_last_spawn = 0



    for car in cars_on_screen:
        car.cars_move()

    for car in cars_on_screen:
        if car.xcor() > 360:
            cars_on_screen.remove(car)

    for car in cars_on_screen:
        if user.distance(car) < 25:
            game_is_on = False
            message.write("GAME OVER!", align="center", font=("Courier", 32, "normal"))

    if user.ycor() > 190:
        game_is_on = False
        message.write("You win!", align="center", font=("Courier", 32, "normal"))





screen.exitonclick()
