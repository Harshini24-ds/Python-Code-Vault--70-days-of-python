#iterators and generators
class StudentRecords:

    def __init__(self, students):
        self.students = students
        self.index = 0

    # Iterator → allows looping over students
    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.students):
            student = self.students[self.index]
            self.index += 1
            return student
        else:
            raise StopIteration


#Generator Function
def passed_students(students):
    for name, marks in students:
        if marks >= 50:
            yield name, marks


#Data 
students = [
    ("Harshini", 95),
    ("Ravi", 44),
    ("Priya", 78),
    ("Kumar", 32),
    ("Aishu", 88)
]


#Iterator Usage
print("\n All Student Records (Iterator)")
records = StudentRecords(students)

for s in records:
    print(s)


#Generator Usage
print("\n✅ Passed Students (Generator)")
for s in passed_students(students):
    print(s)

# Output:
# All Student Records (Iterator)
# ('Harshini', 95)
# ('Ravi', 44)
# ('Priya', 78)
# ('Kumar', 32)
# ('Aishu', 88)

# ✅ Passed Students (Generator)
# ('Harshini', 95)
# ('Priya', 78)
# ('Aishu', 88)
