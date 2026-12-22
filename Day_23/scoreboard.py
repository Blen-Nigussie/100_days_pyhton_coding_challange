from turtle import Turtle

FONT = ("Courier", 18, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("black")
        self.hideturtle()
        self.penup()
        self.goto(-230, 270)
        self.level = 1

        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write("Level: {}".format(self.level), align="center", font=FONT)

    def update_level(self):
        self.level += 1
        self.update_scoreboard()
    def game_over(self):
        self.clear()
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)