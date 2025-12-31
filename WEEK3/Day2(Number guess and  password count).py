#number guess game
number=5
guess=int(input("Guess a number between 1 and 10: "))
if guess==number:
    print("Congratulations! You guessed the number.")
else:
    print("Wrong guess, try again.")
    if guess <number:
        print("Lower than the number")
    else:
        print("Higher than the number")

#only password count and password generator

import random
import string

print("Welcome to the Simple Password Generator!")

# Choose password length between 8 and 12
length = random.randint(8, 12)

# Combine characters: letters + digits + special
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ''.join(random.choice(characters) for _ in range(length))

print("Generated password:", password)


#password generator by checking rules
print("Welcome to the Password Generator!")
text=input("Enter a text to give a user name: ")
password = input("Enter a password: ")
#Rule 1: Length 8 to 12
if len(password) < 8 or len(password) > 12:
    print("❌ Password must be between 8 and 12 characters long.")
    # Rule 2: At least one uppercase
has_upper = any(char.isupper() for char in password)

# Rule 3: At least one special character
# Rule 4: At least one digit
special_characters = string.punctuation  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
has_special = any(char in special_characters for char in password)
has_digit = any(char.isdigit() for char in password)

if (has_upper and has_special) and has_digit:
    print("✅ Password is valid!")
else:
    print("❌ Password must contain at least one uppercase letter and one special character,❌ Password must contain at least one digit.")