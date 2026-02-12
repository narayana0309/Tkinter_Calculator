import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(False, False)
entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    bg="black",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipadx=10)
def press(v):
    entry.insert(tk.END, v)
def clear():
    entry.delete(0, tk.END)
def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", "C", "=", "+"
]
row = 1
col = 0
for btn in buttons:
    if btn == "=":
        action = calc
    elif btn == "C":
        action = clear
    else:
        action = lambda x=btn: press(x)
    tk.Button(
        root,
        text=btn,
        font=("Segoe UI", 14),
        width=5,
        height=2,
        command=action
    ).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1
root.mainloop()
