from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("CBD Banks")
root.geometry("650x400")
root.configure(bg="lightblue")
upload = Image.open("c:\\Users\\karth\\OneDrive\\Desktop\\Python Course\\Module5\\Lesson5\\bank image.jpg")
upload = upload.resize(((300, 300)))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg="lightblue")
label.place(x=180, y=20)
lbl = Label(root, text="Hey User welcome to CBD Banks", font=("Arial", 20, "bold"), bg="lightblue")
lbl.place(relx=0.5, y=340, anchor=CENTER)
def msg():
    MsgBox = messagebox.showinfo("CBD Banks", "This is a simple version of CBD banks. You can use it to calculate the total amount of money you have in your account.")
    if MsgBox=="ok":
      Topwindow()
button = Button(root, text="Get Started", font=("Arial", 12, "bold"), command=msg, bg="brown", fg="white")
button.place(x=260, y=360)
def Topwindow():
    new_window = Toplevel(root)
    new_window.title("CBD Banks Calculator")
    new_window.geometry("600x350+50+50")
    lbl = Label(new_window, text="Enter total amount of money:", font=("Arial", 12), bg="lightgrey")
    entry = Entry(new_window, font=("Arial", 12))
    l = Label(new_window, text="Here are the number of notes for each denomination:", font=("Arial", 12), bg="lightgrey")
    l1 = Label(new_window, text="2000: ", font=("Arial", 12), bg="lightgrey")
    l2 = Label(new_window, text="500: ", font=("Arial", 12), bg="lightgrey")
    l3 = Label(new_window, text="200: ", font=("Arial", 12), bg="lightgrey")
    l4 = Label(new_window, text="100: ", font=("Arial", 12), bg="lightgrey")
    t1 = Entry(new_window, font=("Arial", 12))
    t2 = Entry(new_window, font=("Arial", 12))
    t3 = Entry(new_window, font=("Arial", 12))
    t4 = Entry(new_window, font=("Arial", 12))
    def calculate():
        try:
            amount = int(entry.get())
            notes_2000 = amount // 2000
            amount %= 2000
            notes_500 = amount // 500
            amount %= 500
            notes_200 = amount // 200
            amount %= 200
            notes_100 = amount // 100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t4.delete(0, END)
            t1.insert(0, str(notes_2000))
            t2.insert(0, str(notes_500))
            t3.insert(0, str(notes_200))
            t4.insert(0, str(notes_100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer amount.")
    btn = Button(new_window, text="Calculate", font=("Arial", 12), command=calculate, bg="brown", fg="white")
    lbl.place(x=230, y=50)
    entry.place(x=230, y=80)
    l.place(x=140, y=170)
    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    l4.place(x=180, y=290)
    t1.place(x=240, y=200)
    t2.place(x=240, y=230)
    t3.place(x=240, y=260)
    t4.place(x=240, y=290)
    btn.place(x=240, y=120)
    new_window.mainloop()

root.mainloop()
