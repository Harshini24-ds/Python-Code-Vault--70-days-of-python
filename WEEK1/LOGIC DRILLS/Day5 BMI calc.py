#IF ELSE STATEMENT
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))
h=height/100
if h<= 0:
    print("Height must be greater than zero")
bmi = weight / ( h** 2)
if bmi < 18.5:
    print("Underweight")
elif 18.5 <= bmi < 24.9:
    print("Norm164al weight")
elif 25 <= bmi < 29.9:
    print("Overweight")
else:
    print("Obesity")