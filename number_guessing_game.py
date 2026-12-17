import random

number = random.randint(1, 10)
guess = 0
attempts = 0

while guess != number:
    guess = int(input("Guess a number (1-10): "))
    attempts += 1

    if guess == number:
        print("Correct! You won!")
        print("Attempts:", attempts)

    elif guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")