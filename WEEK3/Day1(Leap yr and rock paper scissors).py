#leap year
n= int(input("Enter a year: "))
if (n%4 ==0 and n%100 != 0) or (n%400 == 0):
    print(f"{n} is a leap year.")
else:
    print(f"{n} is not a leap year.")

#rock paper scissors
n=input("Enter your choice (rock, paper, scissors): ").lower()
m= input("Enter opponent's choice (rock, paper, scissors): ").lower()
if(n=="rock" and m== "scissors") or (n=="scissors" and m=="paper") or (n=="paper" and m=="rock"):
    print("You win!")
else:
    print("You loose!")

#Playing with computer
import random

print("Rock, Paper, Scissors Game!")
print("----------------------------")

# Options
options = ["rock", "paper", "scissors"]

# Get user choice
user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

# Check if input is valid
if user_choice not in options:
    print("Invalid choice! Please choose rock, paper, or scissors.")
else:
    # Computer randomly picks
    computer_choice = random.choice(options)

    print(f"Computer chose: {computer_choice}")

    # Decide winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("Computer wins!")
