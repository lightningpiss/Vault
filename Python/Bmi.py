Height = float(input("How tall are you(in meters)?: "))
Weight = float(input("Whats your weight(in kg)?: "))
Bmi = Weight / (Height ** 2)
print(Bmi)
if Bmi <=18.50:
    print("You are underweight.")
elif Bmi <=24.99:
    print("You are normal weight.")
elif Bmi <=25.00:
    print("You are overweight.")
elif Bmi >=28.00:
    print("You fat fuck.")
