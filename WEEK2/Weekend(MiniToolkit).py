#Minitoolkit\
# This file contains various mini programs for different tasks.
# Each program is designed to perform a specific function, such as reversing a string, checking for palindromes, generating Fibonacci numbers, and calculating factorials.
# WEEK2/Weekend(MiniToolkit).py
# Weekend_Week2_MiniToolkit.py

def reverse_string():
    text = input("Text: ")
    print("Reversed:", text[::-1])

def check_palindrome():
    text = input("Word: ")
    if text == text[::-1]:
        print("Palindrome!")
    else:
        print("Not a palindrome.")

def fibonacci():
    n = int(input("How many? "))
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

def factorial():
    num = int(input("Number: "))
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    print(f"Factorial: {fact}")

tasks = []
def todo():
    while True:
        print("\n1. Add")
        print("2. View")
        print("3. Remove")
        print("4. Back")

        ch = input("Choice: ")
        if ch == '1':
            tasks.append(input("Task: "))
        elif ch == '2':
            for idx, t in enumerate(tasks, 1):
                print(f"{idx}. {t}")
        elif ch == '3':
            num = int(input("Remove task #: ")) - 1
            if 0 <= num < len(tasks):
                tasks.pop(num)
        elif ch == '4':
            break
        else:
            print("Invalid")

while True:
    print("\n== Mini Toolkit ==")
    print("1. Reverse String")
    print("2. Palindrome Checker")
    print("3. Fibonacci Generator")
    print("4. Factorial Calculator")
    print("5. To-Do List")
    print("6. Exit")

    choice = input("Select: ")
    if choice == '1': reverse_string()
    elif choice == '2': check_palindrome()
    elif choice == '3': fibonacci()
    elif choice == '4': factorial()
    elif choice == '5': todo()
    elif choice == '6': break
    else: print("Invalid")
# End of Mini Toolkit1