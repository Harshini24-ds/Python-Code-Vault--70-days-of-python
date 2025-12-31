#hangman game
import random
#name_to_guess=input("Enter your name: ")
#my_guess=input("Enter a letter: ")
#print("Welcome",name_to_guess,"!")
#rand=random()
#for i in name_to_guess:
#    if my_guess==random(name_to_guess):
#        print("You win")
# 1) Word list
words = ["python", "hangman", "computer", "keyboard", "laptop"]

# 2) Choose a random word
word = random.choice(words)
guessed_letters = []
wrong_attempts = 0
max_attempts = 6

print("🎮 Welcome to Hangman! Try to guess the word.")

# 3) Game loop
while wrong_attempts < max_attempts:
    # Display current word state
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    # Check win
    if "_" not in display:
        print("🎉 You WON! The word was:", word)
        break

    # Get user guess
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        print("✅ Correct!")
        guessed_letters.append(guess)
    else:
        print("❌ Wrong!")
        wrong_attempts += 1
        guessed_letters.append(guess)
        print(f"Wrong attempts: {wrong_attempts}/{max_attempts}")

# Lose condition
if wrong_attempts == max_attempts:
    print("💀 Game Over! The word was:", word)
