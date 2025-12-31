#screen pet app
import tkinter as tk
from PIL import Image,ImageTk
root=tk.Tk()
root.title("My Pet App")
root.geometry("400x400")
root.resizable(False,False)

#load images
img=Image.open(r"C:\Users\harsh\Desktop\Python\WEEK9\pet.jpg")
img=img.resize((120,120))
pet_img=ImageTk.PhotoImage(img)

#label
pet_label=tk.Label(root,image= pet_img)
pet_label.place(x=0,y=150)

#position
x=0
direction=1

#create function
def move_pet():
    global x,direction
    x+=5*direction
    if x>380:
        direction=-1
    elif x<0:
        direction=1
    pet_label.place(x=x,y=150)
    root.after(50,move_pet)
    
move_pet()
root.mainloop()
