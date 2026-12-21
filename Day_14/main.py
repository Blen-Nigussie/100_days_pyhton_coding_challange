from art import logo, vs
from data import data
import random

def format_data(account):
    """Format the account data into a printable format"""
    account_name = account['name']
    account_desc = account['description']
    account_country = account['country']
    return (f"{account_name} , a {account_desc} , from {account_country}")

def check_answer(guess, a_followers, b_followers):
    """Takes the user guess and follower count  and return if they got right."""

    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"

# Display the logo
print(logo)
score = 0
account_b = random.choice(data)
game_should_continue = True
while game_should_continue:
    #Generate a random account from the game data.
    account_a = account_b
    account_b = random.choice(data)
    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A : {format_data(account_a)}")
    print(vs)
    print(f"Against B : {format_data(account_b)}")
    # Ask user for a guess
    guess = input("Who has mor followers? Type 'A' or 'B' ").lower()

    # check if the user is correct
    # Get followers count of each account
    a_followers_count = account_a['follower_count']
    b_followers_count = account_b['follower_count']
    # use if statement to check if user is correct

    is_correct = check_answer(guess, a_followers_count, b_followers_count)
    # Give the user feedback on their guess
    # score keeping
    if is_correct:
        score += 1
        print(f"you got right! Current score : {score}")
    else:
        game_should_continue = False
        print(f"you got wrong. Final score : {score}")

# Make the game repeatable






# ------------ MY code ------------------
# # select the first from the disctionary and write the name the job and country
# end_of_game = False
# while not end_of_game:
#     compare_1 = random.choice(data)
#     # print(compare_1)
#     name = compare_1['name']
#     description = compare_1['description']
#     country = compare_1['country']
#     follower_count = compare_1['follower_count']
#     print(f"Compare A : {name} , a {description} , from {country}")
#     # print the vs
#     print(vs)
#     # check the follower size and compare if it is score by one
#     compare_2 = random.choice(data)
#     name_2 = compare_2['name']
#     description_2 = compare_2['description']
#     country_2 = compare_2['country']
#     follower_count_2 = compare_2['follower_count']
#     print(f"Against B : {name_2} , a {description_2} , from {country_2}")
#     # Check who has more folowers
#     user_choice = input("Who has more followers ? Type A or B : ").upper()
#
#
#     score = 0
#
#     if user_choice == 'A':
#         if follower_count > follower_count_2:
#             score += 1
#             print("you win")
#             score += 1
#         else:
#             end_of_game = True
#             print("You lost")
#     if user_choice == 'B':
#         if follower_count < follower_count_2:
#             print("you win")
#             score += 1
#         else:
#             end_of_game = True
#             print("You loss")
#     print(f"Your score : {score}")
#
#
# end the game when it make it wrong