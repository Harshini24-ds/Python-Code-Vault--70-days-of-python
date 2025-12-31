while True:
    choice = int(input())
    if choice == 1:
        print("Percentage Calculator")
        total_marks = float(input("Enter total marks: "))
        obtained_marks = float(input("Enter obtained marks: "))
        percent=(obtained_marks/total_marks )*100
        print(f"Percentage: {percent:.2f}%")
    elif choice == 2:
        print("marks calculator")
        total_marks = float(input("Enter total marks: "))
        percent = float(input("Enter percentage: "))
        obtained_m=(percent/100)*total_marks
        print(f"Marks: {obtained_m:.2f}")
    elif choice == 3:
        print("Exit")
        break