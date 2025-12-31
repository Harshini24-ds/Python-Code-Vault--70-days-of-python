#quiz app
# List of questions
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["1. Delhi", "2. Mumbai", "3. Chennai"],
        "answer": "1"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["1. Earth", "2. Mars", "3. Jupiter"],
        "answer": "2"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["1. 5", "2. 7", "3. 8"],
        "answer": "3"
    }
]

score = 0

# Ask each question
for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    user_answer = input("Enter the option number: ")

    if user_answer == q["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")

print("\n🎉 Quiz Completed!")
print(f"Your score: {score}/{len(questions)}")


#Custom Quiz App
print("🎓 Welcome to the Custom Quiz App!")

# Ask how many questions the user wants to add
num_questions = int(input("How many questions do you want to add? "))

questions = []

# Get questions and answers from user
for i in range(num_questions):
    print(f"\nQuestion {i+1}:")
    question_text = input("Enter your question: ")

    options = []
    for j in range(3):  # 3 options per question
        option = input(f"Enter option {j+1}: ")
        options.append(f"{j+1}. {option}")

    correct_option = input("Enter the number of the correct option (1/2/3): ")

    questions.append({
        "question": question_text,
        "options": options,
        "answer": correct_option
    })

print("\n✅ All questions added! Let’s start the quiz.")

score = 0

# Run the quiz
for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    user_answer = input("Your answer (1/2/3): ")

    if user_answer == q["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")

print("\n🎉 Quiz Completed!")
print(f"Your score: {score}/{num_questions}")


#Simple Alarm Clock
import time
import datetime
while True:
    user_input = input("Enter the time for the alarm (HH:MM): ")
    now = datetime.datetime.now()
    current_time = now.strftime("%H:%M")
    print("Exact current time:", now)
    if current_time == user_input:
        print("Alarm ringing!")
        break
    else:
        print("Not the right time yet. Current time is:", now)
        