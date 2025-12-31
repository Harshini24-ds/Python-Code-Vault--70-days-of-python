#fibonacci
n=int(input("Enter number:"))
a,b=0,1
if n<=0:
    print("Not a fibonacci number")
elif n==1 or n>1:
    for _ in range(n):
        print(a)
        a,b=b,a+b