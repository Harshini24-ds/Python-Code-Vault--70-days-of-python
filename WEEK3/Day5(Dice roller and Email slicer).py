#dice roller
import random
total=0
n=int(input("How many dice do you want to roll? "))
for i in range(n):
    roll=random.randint(1,6)
    print(f"Dice {i+1} rolled: {roll}")
    total+=roll
print(total)

#Email SLicer
name=input("Enter your name")
email=input("enter your email")
user_name,domain=email.split('@')
print(f"User Name: {user_name}")
print(f"Domain: {domain}")
