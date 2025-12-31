# Weekend_Utility_CLI.py
while True:
    print("\n=== Personal Utility CLI ===")
    print("1. Greeting")
    print("2. Calculator")
    print("3. Odd/Even Checker")
    print("4. Multiplication Table")
    print("5. BMI Calculator")
    print("6. Exit")

    choice = input("Choose: ")
    if choice == '1':
        name=input("Enter your name: ")
        print(f"Hello, {name}!")
    elif choice == '2':
        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))
        op = input("Choose + - * / : ")
        if op == '+':
            print(num1 + num2)
        elif op == '-':
            print(num1 - num2)
        elif op == '*':
            print(num1 * num2)
        elif op == '/':
            print(num1 / num2 if num2 != 0 else "Divide by zero!")
        else:
            print("Invalid op")
    elif choice == '3':
        num = int(input("Enter number: "))
        print("Even" if num % 2 == 0 else "Odd")
    elif choice == '4':
        num = int(input("Number for table: "))
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")
    elif choice == '5':
        weight = float(input("Weight (kg): "))
        height = float(input("Height (m): "))
        h= height /100
        bmi_value = weight / (h ** 2)
        print(f"BMI: {bmi_value:.2f}")
    elif choice == '6':
         break