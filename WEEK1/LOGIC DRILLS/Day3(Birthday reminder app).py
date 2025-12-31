birthdays = []

n = int(input("How many birthdays do you want to store? "))
for _ in range(n):
    name = input("Enter name: ")
    date = input("Enter birthday (e.g. June 1): ")
    birthdays.append((name, date))

print("\n📅 Upcoming Birthdays:")
for name, date in birthdays:
    print(f"🎈 {name} — {date}")

#multiplication
