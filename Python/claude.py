correctNum = 7
maxAttempts = 3
for attempts in range(1, maxAttempts + 1):
    enterNum = int(input(f"Attempts{attempts}/{maxAttempts} Guess the number: "))
    if enterNum == correctNum:
        print("You got it!")
        break
    elif enterNum < correctNum:
        print("Too low!")
    elif enterNum > correctNum:
        print("Too high!")
else:
    print("Game over! The number was 7.")
