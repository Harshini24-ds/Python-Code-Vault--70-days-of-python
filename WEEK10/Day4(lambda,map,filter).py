#Student marks processing using lambda, map, filter
students = [
    ("Harshini", 45),
    ("Ravi", 60),
    ("Priya", 30),
    ("Kumar", 85),
    ("Aishu", 55)
]

# 1️⃣ Add 5 bonus marks
updated = list(map(lambda s: (s[0], s[1] + 5), students))


# 2️⃣ Filter passed students
passed = list(filter(lambda s: s[1] >= 50, updated))


# 3️⃣ Sort by marks (descending)
sorted_students = sorted(passed, key=lambda s: s[1], reverse=True)


print("🎯 Final Result:")
for s in sorted_students:
    print(s)

# Output:
# 🎯 Final Result:
# ('Kumar', 90)
# ('Aishu', 60)
# ('Ravi', 65)
# Explanation:
# 1. We first use `map` with a `lambda` function to add 5 bonus marks to each student's score.
# 2. Next, we use `filter` with another `lambda` to keep only those students who have passed (marks >= 50).
# 3. Finally, we sort the filtered list of students in descending order based on their marks using `sorted` with a `lambda` as the key.
# The final output displays the names and updated marks of the students who passed, sorted by their scores.
