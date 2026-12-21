# from turtle import Turtle , Screen
#
# # this is how we construct a new object
# timmy = Turtle() # how ce get object from the blue prints
# print(timmy)
#
# timmy.shape("turtle")
#
# timmy.color("blue")
#
# timmy.forward(100)
#
# my_screen = Screen()
#
# print(my_screen.canvheight)
#
# my_screen.exitonclick()

from prettytable import PrettyTable

# ----- make an object from the PrettyTable class ----

table = PrettyTable()
# This is how we use the methods of an object
table.add_column("Pokemon Name", ["Pikachu", "Scuirtle", "Charmaner"])
table.add_column("Type", ["Electric", "Water", "Fire"])

# This shows how do we manipulate the attribute
table.align = "l"
print(table)






