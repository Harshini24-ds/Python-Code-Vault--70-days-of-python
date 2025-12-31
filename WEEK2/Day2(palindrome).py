# Day2_palindrome.py

text = input("Enter word: ")
if text == text[::-1]:
    print("Palindrome!")
else:
    print("Not a palindrome.")

#for numbers
num = int(input("Enter number: "))
if num == str(num)[::-1]: #typecasting to string for comparison
     print("Palindrome!")
else:
    print("Not a palindrome.")

#advanced palindrome
s = "zzaxmro"
s_list = list(s)
count = 0

i = 0
j = len(s_list) - 1

while i < j:
    if s_list[i] != s_list[j]:
        # Insert the left character **after j**, to mirror it correctly
        s_list.insert(j + 1, s_list[i])
        count += 1
        j += 1  # move right because list got longer
    i += 1
    j -= 1

palindrome = "".join(s_list)
print("Original:", s)
print("Palindrome:", palindrome)
print("Letters inserted:", count)



