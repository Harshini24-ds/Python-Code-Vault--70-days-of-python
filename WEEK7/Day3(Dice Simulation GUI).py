#dice simulation gui
import tkinter as tk
import random
def roll_dice():
    num_dice=int(entry.get()) #get number of dice
    if num_dice<=0:
        result_label.config(text="Enter a positive integer") #popup
        return
    dice_values = [random.randint(1, 6) for _ in range(num_dice)]
    total=sum(dice_values)
    result_label.config(text=f"Dice:{dice_values} \n Total:{total}")
root=tk.Tk()
entry=tk.Entry(root)

root.title("Dice Roller")
root.geometry("300x300")

tk.Label(root,text="Input").pack()
entry.pack(pady=10)


roll_dice=tk.Button(root,text="Roll dice",command=roll_dice)
roll_dice.pack(pady=5)

result_label=tk.Label(root,text="",font=("Arial,20"))
result_label.pack(pady=10)

root.mainloop()












