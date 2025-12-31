from tkinter import *
import time

root = Tk()
root.title("Digital Clock")
root.geometry("350x120")

label = Label(root, font=("Arial", 40), bg="black", fg="cyan")
label.pack(pady=20)

def update_time():
    time_now = time.strftime("%H:%M:%S")
    label.config(text=time_now)
    root.after(1000, update_time)

update_time()
root.mainloop()
