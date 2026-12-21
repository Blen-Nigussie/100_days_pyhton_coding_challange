from tkinter import Menu

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
espresso = MENU["espresso"]
latte = MENU["latte"]
cappuccino = MENU["cappuccino"]


# TODO 1 : prompt user asking what would you like
user_choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
machine_on = True
# TODO 2 : Turn of the coffee machine by entering off to the prompt
if user_choice == "off":
    machine_on = False
# TODO 3 : print report when the user enters report
current_water = resources["water"]
current_milk = resources["milk"]
current_coffee = resources["coffee"]
if user_choice == "report":
    print(f"Water: {current_water}ml\nMilk : {current_milk}ml\nCoffee : {current_coffee}g")

# TODO 4 : check if the resources are sufficient
def resource_checker(choice, water, milk, coffee):
    if choice == "espresso":
        if water < espresso["ingredients"]["water"]:
            print("Sorry, you don't have enough water!")
        if coffee < espresso["ingredients"]["coffee"]:
            print("Sorry, you don't have enough coffee!")
        print("Please enter coin")
        water -= espresso["ingredients"]["water"]
        coffee -= espresso["ingredients"]["coffee"]
    elif choice == "latte":
        if water < latte["ingredients"]["water"]:
            print("Sorry, you don't have enough water!")
        if coffee < latte["ingredients"]["coffee"]:
            print("Sorry, you don't have enough coffee!")
        if milk < latte["ingredients"]["milk"]:
            print("Sorry, you don't have enough milk!")
        print("Please enter coin")
        water -= latte["ingredients"]["water"]
        coffee -= latte["ingredients"]["coffee"]
        milk -= latte["ingredients"]["milk"]
    elif choice == "cappuccino":
        if water < cappuccino["ingredients"]["water"]:
            print("Sorry, you don't have enough water!")
        if milk < cappuccino["ingredients"]["milk"]:
            print("Sorry, you don't have enough milk!")
        if coffee < cappuccino["ingredients"]["coffee"]:
            print("Sorry, you don't have enough coffee!")
        print("Please enter coin")
        water -= cappuccino["ingredients"]["water"]
        coffee -= cappuccino["ingredients"]["coffee"]
        milk -= cappuccino["ingredients"]["milk"]
    else:
        print("Invalid choice!")


resource_checker(user_choice, current_water, current_milk, current_coffee)

# TODO 5 : process the coins

def coin_processor(quart, dime, nickle, pennie):


    return quart * 0.25 + dimes * 0.10 + nickles * 0.5 + pennies * 0.1

#  TODO 6 : Check the money entered
if user_choice == "espresso" or user_choice == "latte" or user_choice == "cappuccino":
    quarters = float(input("How many quarters? : "))
    dimes = float(input("How many dimens? : "))
    nickles = float(input("How many nickles? : "))
    pennies = float(input("How many pennies? : "))

    amount_entered = coin_processor(quarters, dimes, nickles, pennies)

# TODO 7 : check the transaction successfully

    if user_choice == "espresso":
        if amount_entered < MENU["espresso"]["cost"]:
            print("Sorry, you don't have enough enough money!")
        else:
            print("Thank you for your pay!")
            change = round((amount_entered - MENU["espresso"]["cost"]),3)
            print(f"Here is your change ${change}")
            print("Enjoy your espresso!")
    if user_choice == "latte":
        if amount_entered < MENU["latte"]["cost"]:
            print("Sorry, you don't have enough enough money!")
        else:
            print("Thank you for your pay!")
            change = round((amount_entered - MENU["latte"]["cost"]),3)
            print(f"Here is your change ${change}")
            print("Enjoy your latte!")
    if user_choice == "cappuccino":
        if amount_entered < MENU["cappuccino"]["cost"]:
            print("Sorry, you don't have enough enough money!")
        else:
            print("Thank you for your pay!")

            change = round((amount_entered - MENU["cappuccino"]["cost"]),3)
            print(f"Here is your change ${change}")
            print("Enjoy your cappuccino!")



# TODO 8 : Make coffee
print(current_water, current_milk, current_coffee)