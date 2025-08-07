import tkinter as tk
from tkinter import messagebox

# Stock prices
portfolio = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 490,
    "BITCOIN": 560,
    "FIREFOX": 240
}

user_port = {}

# Function to add stock
def add_stock():
    stock = stock_entry.get().upper()
    qty = qty_entry.get()

    if stock not in portfolio:
        messagebox.showerror("Invalid Stock", "Stock not found in the available list.")
        return

    try:
        qty = int(qty)
    except ValueError:
        messagebox.showerror("Invalid Quantity", "Quantity must be a number.")
        return

    if stock in user_port:
        user_port[stock] += qty
    else:
        user_port[stock] = qty

    stock_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)
    update_output()

# Function to update the output
def update_output():
    output_text.delete(1.0, tk.END)
    total = 0
    summary = ""

    for key, quantity in user_port.items():
        price = portfolio[key]
        investment = price * quantity
        total += investment
        line = f"{key}: Quantity = {quantity}, Price = ${price}, Total = ${investment}"
        summary += line + "\n"

    summary += f"\nTotal Investment Value = ${total}"
    output_text.insert(tk.END, summary)

# Function to save to file
def save_to_file():
    total_summary = output_text.get(1.0, tk.END).strip()
    if not total_summary:
        messagebox.showinfo("Nothing to Save", "Please add some stocks before saving.")
        return

    with open("rafyan_stock_portfolio_summary.txt", "w") as file:
        file.write("Rafyan's Stock Portfolio Summary\n")
        file.write("=" * 40 + "\n")
        file.write(total_summary)
    
    messagebox.showinfo("Saved", "Summary saved as 'rafyan_stock_portfolio_summary.txt'.")

# GUI setup
root = tk.Tk()
root.title("Rafyan's Stock Portfolio Tracker")
root.geometry("600x600")
root.config(bg="#f5f5f5")

tk.Label(root, text="Rafyan's Stock Portfolio Tracker (CODE ALPHA TASK)", font=("Helvetica", 16, "bold"), bg="#f5f5f5").pack(pady=10)

# Show available stocks
tk.Label(root, text="Available Stocks and Prices:", font=("Helvetica", 12, "bold"), bg="#f5f5f5").pack()
stock_list = "\n".join([f"{k}: ${v}" for k, v in portfolio.items()])
tk.Label(root, text=stock_list, bg="#f5f5f5", font=("Courier", 10)).pack(pady=5)

# Input Frame
frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=10)

tk.Label(frame, text="Stock Symbol:", bg="#f5f5f5").grid(row=0, column=0, padx=5)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=0, column=1)

tk.Label(frame, text="Quantity:", bg="#f5f5f5").grid(row=1, column=0, padx=5)
qty_entry = tk.Entry(frame)
qty_entry.grid(row=1, column=1)

tk.Button(root, text="➕ Add to Portfolio", command=add_stock, bg="#007acc", fg="white", width=20).pack(pady=5)
tk.Button(root, text="💾 Save Summary", command=save_to_file, bg="green", fg="white", width=20).pack(pady=5)

# Output Text Box
output_text = tk.Text(root, height=15, width=65)
output_text.pack(pady=10)

root.mainloop()