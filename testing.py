import random

def get_choices():
    #player_choice = "rock"
    player_choice  = input("Enter a choice (rock, paper ,scissors)")

    #computer_choice = "paper"
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)

    choices = {"player" : player_choice, "computer" : computer_choice}
    return choices

choice = get_choices()
print(choice)

print(get_choices())


fruit = ["Kiwi", "Banana", "Pineapple"]
favorite_fruit = random.choice(fruit)
print(favorite_fruit)



def greeting():
    return "Hello"

print(greeting())

response = greeting()
print(response)


