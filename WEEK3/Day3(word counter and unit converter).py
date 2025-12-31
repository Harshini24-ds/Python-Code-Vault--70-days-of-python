#word counter
#def count(text):
#    text=count.split()
  #  print(count(text))
text=input("Enter a text to count words: ")
word_count = len(text.split())
print(word_count)

#using a function to count words
def count_words(text):
    words = text.split()
    return len(words)

# Example usage
my_text = "Hello, how are you today?"
print("Word count:", count_words(my_text))

#unit converter
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
print("Celsius to Fahrenheit Converter")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius_to_fahrenheit(celsius)
print(fahrenheit, "Fahrenheit")

print("Welcome to the Simple Unit Converter!")

print("1. Kilometers to Miles")
print("2. Miles to Kilometers")

choice = input("Choose an option (1 or 2): ")

if choice == "1":
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"{km} kilometers is equal to {miles} miles.")
elif choice == "2":
    miles = float(input("Enter distance in miles: "))
    km = miles / 0.621371
    print(f"{miles} miles is equal to {km} kilometers.")
else:
    print("Invalid option! Please choose 1 or 2.")
