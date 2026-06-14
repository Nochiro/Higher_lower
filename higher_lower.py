import random
from art import logo
from game_data import data
from typer import clear
from art import vs



def game_format():
    number1 = random.choice(data)
    number2 = random.choice(data)
    clear()
    score = 0
    should_continue = False  
    while not should_continue:
        print(logo)
        print(f"Compare A: {number1['name']}, a {number1['description']} from {number1['country']}")
        print(vs)
        print(f"Against B: {number2['name']}, a {number2['description']} from {number2['country']}")
        guess = input("Who has more followers? Type 'A' or 'B': ").lower()
        if number1['follower_count'] > number2['follower_count']:
            if guess == "a":
                print("Correct!")
                score += 1
                number1 = number2
                number2 = random.choice(data)
                while number1 == number2:
                    number2 = random.choice(data)
            else:
                print(f"Sorry, that's wrong. Final score: {score}")
                should_continue = True
        elif number1['follower_count'] < number2['follower_count']:
            if guess == "b":
                print("Correct!")
                score += 1
                number1 = number2
                number2 = random.choice(data)
                while number1 == number2:
                    number2 = random.choice(data)
            else:
                print(f"Sorry, that's wrong. Final score: {score}")
                should_continue = True
game_format()        