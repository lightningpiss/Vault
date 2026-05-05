# Age = int(input("Enter age: "))
# if 0 <= Age <=12:
#     print("Child")
# elif 13 <= Age <=19:
#     print("Teenager")
# elif 20 <= Age <=64:
#     print("Adult")
# elif Age > 65:
#     print("Senior")


# Temp = float(input("Input Temp: "))
# if Temp < 10:
#     print("Wear a jacket.")
# elif Temp >= 10 and Temp <= 24:
#     print("A light jacket is fine.")
# else:
#     print("T-Shirt weather!")


# Score = int(input("Enter Score: "))
# if Score >= 90 and Score <= 100:
#     print("A")
# elif Score >= 80 and Score <= 89:
#     print("B")
# elif Score >= 70 and Score <= 79:
#     print("C")
# elif Score >= 60 and Score <= 69:
#     print("D")
# elif Score < 60:
#     print("F")
# elif Score > 100:
#     print("Invalid Score.")


# accBalance = float(input("Enter Account balance: "))
# Withdraw = float(input("Ammount u want to withdraw: "))
# remainingBallance = accBalance - Withdraw
# if Withdraw > accBalance:
#     print("Insufficient funds.")
# elif Withdraw == accBalance:
#     print("You withdrew all your money.")
# elif Withdraw < 0:
#     print("Invalid ammount.")
# else:
#     print(f"Withdrawal successful. Remaining balance:{remainingBallance}")

# With claude ai assist
# Password = "Shadow"
# maxAttempts = 5
# for attempt in range(1, maxAttempts + 1):
#     guess = input(f"Attempt {attempt}/{maxAttempts} -Enter the magic word: ").strip()

#     if guess == Password:
#         print("Door Unlocked! You escaped!")
#         break
#     elif len(guess) == len(Password):
#         print("Close... but wrong magic.")
#     elif len(guess) < len(Password):
#         print("The spell is too weak!")
#     else:
#         print("The spell is too powerful! The spell collapses.")
# else:
#     print("You are trapped here forever fn")


# num = int(input("Enter number: "))
# if num == 0:
#     print("0")
# elif num % 2 == 0:
#     print("Even")
# elif num % 2 == 1:
#     print("Odd")


# import myModule

# a = myModule.person1["Age"]
# print(a)

# import math

# num = math.pow(10, 4)
# num2 = math.sqrt(9)
# num3 = math.floor(75.4)  # decimal
# num4 = math.ceil(64.2)  # decimal
# num5 = math.factorial(99)
# print(num)
# print(num2)
# print(num3)
# print(num4)
# print(num5)


import random

random.random()
num = random.randint(1, 10)
print(num)
num2 = random.randrange(0, 10, 2)
print(num2)
