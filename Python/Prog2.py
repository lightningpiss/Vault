print("""
========================
  WELCOME TO MY SYSTEM
========================""")
firstName = input("Enter your first name: ")
lastName = input("Enter your last name: ")
Age = input("Enter your age: ")
quizScore1 = int(input())
quizScore2 = int(input())
quizScore3 = int(input())
userName =firstName [-3:] + lastName [-3:] + Age
print("Username:", userName.upper())
averageScore = (quizScore1 + quizScore2 + quizScore3) /3
print("Average Score:", averageScore)
isPassed = (quizScore1 > 60) and (quizScore2 > 60) and (quizScore3 > 60) and (averageScore >= 75)
List = [userName, averageScore, isPassed]
print("Is Passed?:", isPassed)


