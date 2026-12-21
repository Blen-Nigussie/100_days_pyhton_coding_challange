from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(500,400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
# print(user_bet)

all_turtles = []

is_race_on = False
colors = ["red", "orange", "yellow", "green", "blue",   "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]
#  what angela do
for turtle_index in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[turtle_index])
    new_turtle.goto(x = -230, y = y_positions[turtle_index])
    all_turtles.append(new_turtle)


if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"you win! The {winning_color} turtle is winner")
            else:
                print(f"you lose! The {winning_color} turtle is loss")
        random_distance = random.randint(0,10)
        turtle.forward(random_distance)










# ----- what i am doing ----
# tim = Turtle(shape="turtle")
# tim.penup()
# tim.color(colors[0])
# tim.goto(x = -230 , y = -100)
#
# tommy = Turtle(shape="turtle")
# tommy.penup()
# tommy.color(colors[1])
# tommy.goto(x = -230 , y = -60)
#
# banny = Turtle(shape="turtle")
# banny.penup()
# banny.color(colors[2])
# banny.goto(x = -230 , y = -20)
#
# manny = Turtle(shape="turtle")
# manny.penup()
# manny.color(colors[3])
# manny.goto(x = -230 , y = 20)
#
# lonny = Turtle(shape="turtle")
# lonny.penup()
# lonny.color(colors[4])
# lonny.goto(x = -230 , y = 60)
#
# jonny = Turtle(shape="turtle")
# jonny.color(colors[5])
# jonny.penup()
# jonny.goto(x = -230 , y = 100)





screen.exitonclick()