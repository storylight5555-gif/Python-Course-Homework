from tkinter import *
root = Tk()
root.title("Event Handler")
root.geometry("400x300")
def handle_keypress(event):
    print(f"Key pressed: {event.char}")
root.bind("<Key>", handle_keypress)
def handle_click(event):
    print(f"The button that was clicked:")
button = Button(root, text="Click Me")
button.pack()
button.bind("<Button-1>", handle_click)
root.mainloop()