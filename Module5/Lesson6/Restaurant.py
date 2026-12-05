import tkinter as tk
from tkinter import messagebox, ttk
class Restaurant_ordering_system:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Ordering System")
        self.menu_items = {
            "Pizza": 10,
            "Burger": 8,
            "Pasta": 12,
            "Fries": 5,
            "Salad": 7,
            "Pepsi": 3
        }
        self.exchange_rate = 3.67
        self.setup_background(root)
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        ttk.Label(frame, text="Restaurant Ordering System", font=("Arial", 16)).grid(row=0, column=0, columnspan=3, padx=10, pady=15, sticky="ew")
        self.menulabels = {}
        self.menu_quantitys = {}
        for i, (item, price) in enumerate(self.menu_items.items()):
            lbl = ttk.Label(frame, text=f"{item} (${price})")
            lbl.grid(row=i, column=0, padx=10, pady=5)
            self.menulabels[item] = lbl
            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantitys[item] = quantity_entry
        self.currency_var=tk.StringVar()
        ttk.Label(frame, text ="Currency", font=("Arial", 16)).grid(row=len(self.menu_items)+1,column=0, padx=10,pady=5)
        currency_dropdown=ttk.Combobox(frame,textvariable=self.currency_var,state="readonly",width=18,values=("USA","AED"))
        currency_dropdown.grid(row=len(self.menu_items)+1,column=1, padx=10,pady=5)
        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_menu_prices)
        order_button = ttk.Button(frame,text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.menu_items)+2,columnspan=3, padx=10, pady=10)
    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()
        original_image = tk.PhotoImage(file="C:\\Users\\karth\\OneDrive\\Desktop\\Python Course\\Module5\\Lesson6\\1.png")
        factor_x = max(1, original_image.width() // bg_width)

        factor_y = max(1, original_image.height() // bg_height)

        background_image = original_image.subsample(factor_x, factor_y)
        #background_image = original_image.subsample(original_image.width(),original_image.height())
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
        canvas.image = background_image
    def update_menu_prices(self, *args):
        currency=self.currency_var.get()
        symbol="$" if currency=="USA" else "AED"
        rate=self.exchange_rate if currency=="AED" else 1
        for item, label in self.menulabels.items():
            price=self.menu_items[item]*rate
            label.config(text=f"{item} ({symbol}{price}):")
    def place_order(self):
        total_cost=0
        order_summary = "Order Summery:\n"
        currency = self.currency_var.get()
        symbol="$" if currency=="USA" else "AED"
        rate=self.exchange_rate if currency=="AED" else 1

        for item,entry in self.menu_quantitys.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                price = self.menu_items[item] * rate
                cost = quantity * price
                total_cost += cost

                if quantity > 0:
                    order_summary += (f"{item}: {quantity} x {symbol}{price} = {symbol} {cost}\n") 
        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")

root= tk.Tk()
app = Restaurant_ordering_system(root)
root.geometry("800x600")
root.mainloop()