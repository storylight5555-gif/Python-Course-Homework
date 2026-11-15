from tkinter import *
from tkinter import messagebox

def virus_detected():
    messagebox.showwarning("Alert!", "A virus has been detected on your system. Please take immediate action to remove it.")
root = Tk()
root.title("Virus Detection Alert")
root.geometry("400x200")
button = Button(root, text="Check for Viruses", command=virus_detected)
button.pack(pady=50)
root.mainloop()
