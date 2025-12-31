#Countdown notifier
import time
import datetime
import winsound
n=int(input("Enter the countdown time in seconds: "))
for i in range(n,0,-1):
    now=datetime.datetime.now().strftime("%Y-%m-%d %S")
    print(f"Counting down... {now} and {i} seconds remaining")
    time.sleep(1)
winsound.Beep(1000, 700) # Beep at 1000 Hz for 700 ms