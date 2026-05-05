import random


def guessingGame():
    secretNumber = random.randint(1, 100)
    attempts = 0
    print("Guess a number between 1-100")

    while True:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess < secretNumber:
            print("Too low!")
        elif guess > secretNumber:
            print("Too high!")
        else:
            print(f"Correct guess! You got it in {attempts} attempts!")
            break


guessingGame()
