from turtle import Turtle, Screen
import random
import turtle as t


tim = Turtle()
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

# ------ Draw to octagon
# for i in range(3, 10):
#     for n in range(i):
#         tim.forward(100)
#         tim.right(360 /(i))
#     tim.color(random.choice(colors))

# ----- Generate random walk
# directions = [0, 90, 180, 270]
# for i in range(200):
#     tim.color(random_color())
#     tim.pensize(7)
#     tim.forward(20)
#     tim.setheading(random.choice(directions))
#     # tim.speed("fastest")

def draw_spirograph(size_of_gap):
    # ---- Spirograph drawing ----
    for i in range(int(360 / size_of_gap)):
        tim.circle(100)
        tim.pencolor(random_color())
        # tim.left(5)  THis is possible but we can also use heading
        current_heading = tim.heading()
        tim.setheading(current_heading + size_of_gap  )
        tim.speed("fastest")


draw_spirograph(5)



screen = Screen()
screen.exitonclick()