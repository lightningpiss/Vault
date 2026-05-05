# def Addition(a, b):
#     return a + b
# def Subtraction(a, b):
#     return a - b
# def Division(a, b):
#     if b == 0:
#         return "Invalid."
#     return a / b
# def Multiplication(a, b):
#     return a * b
# def Power(a, b):
#     return a ** b
# print("Welcome to PyCalc!")
# print("""Choose Operation:
#     1. +
#     2. -
#     3. /
#     4. *
#     5. ^(**)""")
# chooseOp = int(input("Enter operation: "))
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# if chooseOp == 1:
#     print("Total: ", Addition(num1, num2))
# elif chooseOp == 2:
#     print("Total: ", Subtraction(num1, num2))
# elif chooseOp == 3:
#     print("Total: ", Division(num1, num2))
# elif chooseOp == 4:
#     print("Total: ", Multiplication(num1, num2))
# elif chooseOp == 5:
#     print("Total: ", Power(num1, num2))
# else:
#     print("Invalid choice.")


# import random
# ranNum = random.randint(1, 100)
# Attempts = 0
# while True:
#     guessNum = int(input("Guess a number between 1-100: "))
#     Attempts += 1
#     if guessNum == ranNum:
#         print(f"You guessed it right! It took you {Attempts} Attempts!")
#         break
#     elif guessNum > ranNum:
#         print("Too high!")
#     elif guessNum < ranNum:
#         print("Too low!")


# import random

# Attempts = 0
# while True:
#     comChoices = random.choice(["Rock", "Paper", "Scissors"])
#     playerChoice = input("Choose: Rock, Paper, Scissors ").title()
#     Attempts += 1
#     print(f"The computer picked: {comChoices}")
#     if comChoices == playerChoice:
#         print("Draw")
#     elif playerChoice == "Rock" and comChoices == "Scissors":
#         print(f"It took you {Attempts} to beat computer!")
#         break
#     elif playerChoice == "Paper" and comChoices == "Rock":
#         print(f"It took you {Attempts} to beat computer!")
#         break
#     elif playerChoice == "Scissors" and comChoices == "Paper":
#         print(f"It took you {Attempts}attempts to beat computer!")
#         break
#     else:
#         print("Computer wins:(")


# quiz = {
#     "Who is the president of the USA?" : "Trump",
#     "What color is he?" : "White",
#     "Is he fat?" : "Yes"
# }
# for question, answer in quiz.items():
#     studAns = input(question + " ").title()
#     if studAns == answer:
#         print("Correct!")
#     else:
#         print("Wrong!")

# def Add(a, b):
#     return a + b
# def Sub(a, b):
#     return a - b
# def Mult(a, b):
#     return a * b
# def Div(a, b):
#     if b == 0:
#         return "Invalid Number"
#     return a / b
# def Pow(a, b):
#     return a ** b



# while True:
#     print("""Welcome to PyCalc!
#     Choose Operation:
#     1. Addition
#     2. Subtraction
#     3. Multiplication
#     4. Division
#     5. Power
#     6. Quit""")
#     fNum = float(input("Enter first number: "))
#     sNum = float(input("Enter second number: "))
#     Operation = int(input("Enter Operation: "))
    
    

#     if Operation == 1:
#         print(f"Result: {Add(fNum, sNum)}")
#     elif Operation == 2:
#         print(f"Result: {Sub(fNum, sNum)}")
#     elif Operation == 3:
#         print(f"Result: {Mult(fNum, sNum)}")
#     elif Operation == 4:
#         print(f"Result: {Div(fNum, sNum)}")
#     elif Operation == 5:
#         print(f"Result: {Pow(fNum, sNum)}")
#     elif Operation == 6:
#         print("You exited the program!")
#         break
#     else:
#         print("Invalid option. Please choose 1-6.")


# # num = int(input("Enter number: "))
# # if num % 2 == 0:
# #     print("Even")
# # else:
# #     print("Odd")

# # secretWord = "Python"
# # maxAttempt = 5
# # print("Guess the word: hint(Snake)")
# # for attempts in range(1, maxAttempt, ):
# #     Guess = input(f"\nAttempts: {attempts} \nAttempts left: {maxAttempt} \nYour guess:").strip().title()
# #     if Guess == secretWord:
# #         print("You guessed the right word!")
# #         break
# #     elif attempts > 4:
# #         print("You ran out of attempts. You lost :(")
# #         break
# #     else:
# #         print("Wrong guess.")