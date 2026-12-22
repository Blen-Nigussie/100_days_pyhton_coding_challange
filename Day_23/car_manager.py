import random
from turtle import Turtle

COLORS = ["red", "blue", "green", "yellow", "cyan", "magenta"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager():
    def __init__(self):
        self.cars = []


    def create_car(self):
        new_car = Turtle("square")
        new_car.left(90)
        new_car.color(random.choice(COLORS))
        new_car.shapesize(stretch_wid=2, stretch_len=1)
        new_car.penup()
        self.cars.append(new_car)

        new_car.goto(self.random_position())

    def random_position(self):
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        return x,y

    def move(self):
        for car in self.cars:
            new_x = car.xcor() - STARTING_MOVE_DISTANCE
            car.goto(new_x,car.ycor())