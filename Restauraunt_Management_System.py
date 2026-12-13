from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class Restaurant:
    def __init__(self, root):
        self.root = root
        root.title("Resaurent Management System")
        root.geometry("800x600")
        self.menu = {
            'FRIES MEAL': 2,
            'BURGERS MEAL': 2,
            'LUNCH MEAL': 3,
            'PIZZA MEAL': 4,
            'DRINKS' : 5,
            'CHEESE BURGER': 5.2
        }
        self.rate = 82
        self.entries = {}
        self.labels = {}
        self.bg = tk.PhotoImage (file="Restaurant (1).png")
        tk.Label (root, image = self.bg).place (x=0, y=0)
        
        frame = ttk.Frame(root)
        frame.place(relx= 0.5, rely = 0.5, anchor= 'center')
        
        ttk.Label(
            frame, text= "Restaurant Order Management", 
            font= ("Arial", 20, "bold")).grid(row= 0, columnspan= 2, pady= 10 )

        for i, (item,price) in enumerate(self.menu.items(), 1):
            label = ttk.Label(frame, text= f"{item}($ {price}):")
            label.grid(row= i, column= 0 , padx= 10, pady= 5)
            self.labels[item] = label

            entry = ttk.Entry(frame, width= 8)
            entry.grid(row= i, column= 1)
            self.entries[item] = entry

        self.currency = tk.StringVar(value="USD")
        ttk.Label(frame, text= "Currency :").grid(row= 7, column= 0)
        dropdown = ttk.Combobox(frame, textvariable= self.currency, values= ['USD', 'INR'], state= 'readonly')
        
        dropdown.grid(row= 7, column= 1)
        dropdown.bind("<<Comboboxselected>>", self.update_prices)
        ttk.Button(frame, text= 'Place order', command= self.place_order).grid(row= 8, columnspan= 2, pady= 10)

    def update_prices(self, event= None):
        symbol = "Rs." if self.currency.get() == "INR" else "$"
        rate = self.rate if self.currency.get() == "INR" else 1
        for item, label in self.labels.items():
            price = self.menu[item ]* rate
            label.config(text= f"{item}({symbol} {price}):")

    def place_order(self):
        total = 0
        summary = "Order Summary\n."
        symbol = "Rs." if self.currency.get() == "INR" else "$"
        rate = self.rate if self.currency.get() == "INR" else 1
        for item, entry in self.entries.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                price = self.menu[item] * rate
                cost = quantity * price
                total += cost
                if quantity > 0:
                    summary +=f"{item}: {quantity} x {symbol}{price} =  {symbol}{cost}\n"
        if total > 0:
            summary += f"\n total cost : {symbol}{total}"
            messagebox.showinfo("Order Placed", summary)
        else:
            messagebox.showerror("ERROR! Please order atleast one item ")

root = tk.Tk()
app = Restaurant(root)
root.mainloop()

               


        

        




