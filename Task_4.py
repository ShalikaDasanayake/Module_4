# The game where the computer draws a random integer between 1 and 10 and user tries to guess the number until they guess the right number.

import random

def guessing_game():
    number = random.randint(1, 10) # Computer draws a random number between 1 and 10
    while True:
        guess = int(input("Guess a number between 1 and 10: "))
        if guess > number:
            print("Too high.")
        elif guess < number:
            print("Too low.")
        else:
            print("Correct! You guessed the number.")
            break

guessing_game()
