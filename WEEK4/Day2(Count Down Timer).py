n=int(input("Enter second for count down:"))
#stopping_time=int(input("Enter stopping time:"))
for i in range(n,-1,-1):
    print(f"Countdown at:{i}")
    #if i== stopping_time:
print("Time's up!")

#partial countdown
n=int(input("Enter second for count down:"))
stopping_time=int(input("Enter stopping time:"))
for i in range(n,-1,-1):
    print(f"Countdown at:{i}")
    if i== stopping_time:
        print("Time's up!")
        break
