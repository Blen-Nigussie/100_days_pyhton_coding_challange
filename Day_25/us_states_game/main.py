import turtle

import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
guessed_states = []
turtle.shape(image)

while len(guessed_states) < 50:

    answer_state = screen.textinput(title=f" {len(guessed_states)}/50 states Correct", prompt="What's another state's name?").title()

    if answer_state == "Exit":
        missing_states = [state for state in all_state if state not in guessed_states]
        # missing_states = []
        # for state in all_state:
        #     if state not in guessed_states:
        #         missing_states.append(state)
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
    print(answer_state)

    data = pandas.read_csv("50_states.csv")
    all_state = data['state'].to_list()

    if answer_state in all_state:
        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        state_data = data[data.state == answer_state]
        t.penup()
        t.goto(state_data.x.item(), state_data.y.item()) #to get a particular value from a particular value
        t.write(answer_state)

#State to learn.csv


# screen.exitonclick()














# def get_mouse_click_coor(x, y):
#     print(x, y)
#
#
# turtle.onscreenclick(get_mouse_click_coor)
#
# turtle.mainloop() # to keep our screen open even it stops running


# screen.exitonclick()