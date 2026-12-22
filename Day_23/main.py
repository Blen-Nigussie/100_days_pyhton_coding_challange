import time
from turtle import Screen
import random

from Day_23.scoreboard import Scoreboard
from Day_23.car_manager import CarManager
from Day_23.player import Player
time_start = 0.1
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()

screen.listen()
screen.onkey(player.move, "Up")
car_manager = CarManager()

scoreboard = Scoreboard()


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    if random.randint(1, 3) == 3:
        car_manager.create_car()

    car_manager.move()

    #Detect collision with the upper wall
    if player.ycor() > 280:
        time.sleep(time_start * 0.9)
        player.reset()
        scoreboard.update_level()

    #Detect collision with the car
    for car in car_manager.cars:
        if player.distance(car) < 20:
            scoreboard.game_over()

            game_is_on = False


screen.exitonclick()
