user_input = input("Enter any value (word or number): ")

# Try converting to number if possible
try:
    value = eval(user_input)  # Safely convert to int, float, list, etc.
except:
    value = user_input        # If eval fails, treat it as string

print(f"Value: {value}")
print(f"Type: {type(value).__name__}")
