s=input()
#v=int(s)
#reverse=v/100
#a=v.append(reverse)
#print(a)
#cant convert a letter to int
# This code is intended to reverse a string input by the user
reverse=s[::-1]
print(reverse)
reversed_string = ''.join(reversed(s)) #iterator that reverses the string
print(reversed_string)
#reversing numbers
num=int(input())
if 10<=num<9999:
    rev=0
    while num>0:
        last=num%10
        rev=rev*10+last
        num//=10
    print(rev)