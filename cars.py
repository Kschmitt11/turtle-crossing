from turtle import Turtle
import random

class Cars(Turtle):
    def __init__(self, lanes, screen_width):
        super().__init__()
        self.penup()
        self.shape("rounded_red.gif")
        self.shapesize(stretch_wid=2, stretch_len=1)


        lane_y = random.choice(lanes)

        start_x = (screen_width // 2) * -1
        self.goto(start_x, lane_y)


    def cars_move(self):
        self.fd(10)







