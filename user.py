from turtle import Turtle

class User(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("green")
        self.penup()
        self.setheading(90)
        self.goto(0, -180)

    def move_up(self):
        self.fd(5)

    def move_back(self):
        self.bk(5)