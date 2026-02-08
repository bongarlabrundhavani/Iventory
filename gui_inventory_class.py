# Create Inventory using gui for save and show (Class Based)

import tkinter as tk
from tkinter import ttk

class InventoryApp:

    DATA_FILE = "inventory.dat"

    def __init__(self, inventory_window):
        self.inventory_window = inventory_window
        self.inventory_window.title("Inventory")
        self.inventory_window.geometry("500x400")
        self.inventory_window.resizable(True, True)

        self.create_widgets()
        self.refresh_table()

    # -------- File Operations --------
    def load_items_from_file(self):
        try:
            with open(self.DATA_FILE, "r") as fp_inventory_items:
                items = fp_inventory_items.read()
                if not items:
                    return []
                else:
                    return eval(items)
        except FileNotFoundError:
            return []

    def save_items(self, items):
        with open(self.DATA_FILE, "w") as fp_inventory_items:
            fp_inventory_items.write(str(items))

    # -------- Button Action --------
    def save(self):
        item_details = {
            "item_id": self.entry_item_id.get(),
            "description": self.entry_description.get(),
            "item_price": self.entry_unit_price.get(),
            "item_stock_quantity": self.entry_stock_quantity.get()
        }

        items = self.load_items_from_file()
        items.append(item_details)
        self.save_items(items)
        self.clear_entries()
        self.refresh_table()

    # -------- Helper Methods --------
    def clear_entries(self):
        self.entry_item_id.delete(0, tk.END)
        self.entry_description.delete(0, tk.END)
        self.entry_unit_price.delete(0, tk.END)
        self.entry_stock_quantity.delete(0, tk.END)

    def refresh_table(self):
        for row in self.inventory_table.get_children():
            self.inventory_table.delete(row)

        items = self.load_items_from_file()
        for item in items:
            self.inventory_table.insert(
                "", tk.END,
                values=(
                    item["item_id"],
                    item["description"],
                    item["item_price"],
                    item["item_stock_quantity"]
                )
            )

    # -------- GUI Creation --------
    def create_widgets(self):

        item_id = tk.Label(self.inventory_window, text="Item ID")
        item_id.grid(row=0, column=0, padx=10, pady=5)

        self.entry_item_id = tk.Entry(self.inventory_window)
        self.entry_item_id.grid(row=0, column=1, padx=10, pady=5)

        description = tk.Label(self.inventory_window, text="Description")
        description.grid(row=0, column=2, padx=10, pady=5)

        self.entry_description = tk.Entry(self.inventory_window)
        self.entry_description.grid(row=0, column=3, padx=10, pady=5)

        unit_price = tk.Label(self.inventory_window, text="UnitPrice")
        unit_price.grid(row=1, column=0, padx=10, pady=5)

        self.entry_unit_price = tk.Entry(self.inventory_window)
        self.entry_unit_price.grid(row=1, column=1, padx=10, pady=5)

        stock_quantity = tk.Label(self.inventory_window, text="StockQuantity")
        stock_quantity.grid(row=1, column=2, padx=10, pady=5)

        self.entry_stock_quantity = tk.Entry(self.inventory_window)
        self.entry_stock_quantity.grid(row=1, column=3, padx=10, pady=5)

        save_show_button = tk.Button(
            self.inventory_window,
            text="Save",
            command=self.save
        )
        save_show_button.grid(row=2, column=0, columnspan=4, pady=10)

        columns = ("Item ID", "Description", "Unit Price", "Stock Qty")
        self.inventory_table = ttk.Treeview(
            self.inventory_window,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.inventory_table.heading(column, text=column)
            self.inventory_table.column(column, width=100)

        self.inventory_table.grid(
            row=3,
            column=0,
            columnspan=4,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        self.inventory_window.rowconfigure(3, weight=1)
        self.inventory_window.columnconfigure((0, 1, 2, 3), weight=1)


# -------- Run Application --------
inventory_window = tk.Tk()
app = InventoryApp(inventory_window)
inventory_window.mainloop()
