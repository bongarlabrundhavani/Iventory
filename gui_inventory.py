 # Create Inventory using gui for save and show

import tkinter as tk
from tkinter import ttk
DATA_FILE = "inventory.dat"
def load_items_from_file():
	try:
		with open(DATA_FILE, "r") as fp_inventory_items:
			items = fp_inventory_items.read()
			if not items:
				return []
			else:
				return eval(items)
	except FileNotFoundError:
		return []

def save_items(items):
	with open(DATA_FILE, "w") as fp_inventory_items:
		fp_inventory_items.write(str(items))

def save():
	item_details = {
	"item_id": entry_item_id.get(),
	"description": entry_description.get(),
	"item_price": entry_unit_price.get(),
	"item_stock_quantity": entry_stock_quantity.get()
	}
	items = load_items_from_file()
	items.append(item_details)
	save_items(items)
	clear_entries()
	refresh_table()

def clear_entries():
	entry_item_id.delete(0, tk.END)
	entry_description.delete(0, tk.END)
	entry_unit_price.delete(0, tk.END)
	entry_stock_quantity.delete(0, tk.END)

def refresh_table():
	for row in inventory_table.get_children():
		inventory_table.delete(row)
	items = load_items_from_file()
	for item in items:
		inventory_table.insert("", tk.END, values = (item["item_id"], item["description"], item["item_price"], item["item_stock_quantity"]))

inventory_window = tk.Tk()
inventory_window.title("Inventory")
inventory_window.geometry("500x400")
inventory_window.resizable(True, True)
item_id = tk.Label(inventory_window, text = "Item ID").grid(row = 0, column = 0, padx = 10, pady = 5)
entry_item_id = tk.Entry(inventory_window)
entry_item_id.grid(row = 0, column = 1, padx = 10, pady = 5)

description = tk.Label(inventory_window, text = "Description").grid(row = 0, column = 2, padx = 10, pady = 5)
entry_description = tk.Entry(inventory_window)
entry_description.grid(row = 0, column = 3, padx = 10, pady = 5)

unit_price = tk.Label(inventory_window, text = "UnitPrice").grid(row = 1, column = 0, padx = 10, pady = 5)
entry_unit_price = tk.Entry(inventory_window)
entry_unit_price.grid(row = 1, column = 1, padx = 10, pady = 5)

stock_quantity = tk.Label(inventory_window, text = "StockQuantity").grid(row = 1, column = 2, padx = 10, pady =5)
entry_stock_quantity = tk.Entry(inventory_window)
entry_stock_quantity.grid(row = 1, column = 3, padx = 10, pady = 5)

save_show_button = tk.Button(inventory_window, text = "Save", command = save).grid(row = 2, column = 0, columnspan = 4, pady = 10)

columns = ("Item ID", "Description", "Unit Price", "Stock Qty")
inventory_table = ttk.Treeview(inventory_window, columns = columns, show = "headings")
for column in columns:
	inventory_table.heading(column, text = column)
	inventory_table.column(column, width = 100)
inventory_table.grid(row = 3, column = 0, columnspan = 4, padx = 10, pady = 10, sticky = "nsew")
inventory_window.rowconfigure(3, weight = 1)
inventory_window.columnconfigure((0, 1, 2, 3), weight = 1)
refresh_table()
inventory_window.mainloop() 



