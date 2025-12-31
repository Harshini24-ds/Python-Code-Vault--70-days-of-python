#Fake name Generator
import requests

# 1️⃣ Get user input
num_names = int(input("How many fake names do you want to generate? "))

# 2️⃣ Call the API
url = f"https://randomuser.me/api/?results={num_names}"  # API URL
response = requests.get(url)

# 3️⃣ Convert JSON response
data = response.json()

# 4️⃣ Extract and print names
print("\nGenerated Fake Names:")
for i, person in enumerate(data['results'], 1):
    first_name = person['name']['first']
    last_name = person['name']['last']
    gender = person['gender']
    print(f"{i}. {first_name} {last_name}, {gender.capitalize()}")
