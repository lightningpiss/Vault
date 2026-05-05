fName = input("FUll name? ")
bDay = int(input("Birthyear? "))
Age = 2026 - bDay
print(Age)
Grade1 = int(input("Grades 1? "))
Grade2 = int(input("Grade 2? "))
studCode = (fName[0:3] + fName[-3:]).upper()
Avg = (Grade1 + Grade2) / 2
List = [studCode, Age, Avg]
print(List)

newName = input("Enter new full name: ")
newCode = (newName[0:3] + newName[-3:]).upper()
List[0] = newCode
delInput = int(input("Enter index you'd like to remove: "))
List.pop(delInput)
eval = (Avg >= 75), (Grade1, Grade2 >= 80) and (Avg >= 75)
List.append(eval)
print(List)
