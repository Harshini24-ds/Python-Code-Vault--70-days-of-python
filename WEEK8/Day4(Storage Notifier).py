#Battery notifier using Python
import psutil
from datetime import datetime
import time
def battery_notifier():
    while True:
        battery=psutil.sensors_battery()
        percent=battery.percent
        plugged=battery.power_plugged

        current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print (f"Checking battery status at {current_time}...")

        if percent<=20 and not plugged:
            print(f"Battery is at {percent}%. Please plug in your charger.")
        elif percent>=80 and plugged:
            print(f"Battery is at {percent}%. You can unplug your charger.")
        else:
            print(f"{percent} {plugged}")
        time.sleep(60)  # Check every 60 seconds
battery_notifier()