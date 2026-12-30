import tkinter as tk
import math

def calculate(op):
    try:
        A = float(entry1.get())
        B_text = entry2.get().strip()
        has_B = B_text != ""
        if has_B:
            B = float(B_text)

        # Single / Double number wale kaam
        if op == "sqrt":
            if has_B:
                result.set(f"Root A = {math.sqrt(A):.2f}  Root B = {math.sqrt(B):.2f}")
            else:
                result.set(f"Root = {math.sqrt(A):.2f}")
            return

        if op == "log":
            if has_B:
                result.set(f"Log A = {math.log(A):.2f}  Log B = {math.log(B):.2f}")
            else:
                result.set(f"Log = {math.log(A):.2f}")
            return

        # 2 numbers wale kaam
        if not has_B:
            result.set("Please enter second number also!")
            return

        if op == "add":
            result.set(f"Sum = {A + B}")
        elif op == "minus":
            result.set(f"Minus = {A - B}")
        elif op == "multiply":
            result.set(f"Multiply = {A * B}")
        elif op == "divide":
            result.set(f"Division = {A / B}")
        elif op == "power":
            result.set(f"Power = {A ** B}")

    except:
        result.set("Please enter valid numbers!")

def clear_all():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result.set("Result")

# Window
win = tk.Tk()
win.title("ZB Calculator")
win.geometry("360x480")
win.config(bg="#D6F5D6")

tk.Label(win, text="ZB CALCULATOR", bg="#D6F5D6", fg="#1B4D1B", font=("Arial", 18, "bold")).pack(pady=10)

result = tk.StringVar()
result.set("Result")
tk.Label(win, textvariable=result, bg="white", fg="#1B4D1B", font=("Arial", 12, "bold"), relief="solid", bd=1, height=2, wraplength=300).pack(padx=20, pady=5, fill="x")

tk.Label(win, text="First Number:", bg="#D6F5D6", fg="#1B4D1B", font=("Arial", 11, "bold")).pack()
entry1 = tk.Entry(win, font=("Arial", 14), justify="center", relief="solid", bd=1)
entry1.pack(pady=3)


entry2 = tk.Entry(win, font=("Arial", 14), justify="center", relief="solid", bd=1)
entry2.pack(pady=3)

frame = tk.Frame(win, bg="#D6F5D6")
frame.pack(pady=10)

buttons = [
    ("Add +", "add"), ("Minus -", "minus"),
    ("Multiply x", "multiply"), ("Divide /", "divide"),
    ("Power ^", "power"), ("Square Root", "sqrt"),
    ("Log", "log"), ("Clear", "clear"),
]

for i, (text, op) in enumerate(buttons):
    r = i // 2
    c = i % 2
    if op == "clear":
        tk.Button(frame, text=text, width=14, bg="#FFB3B3", font=("Arial", 11, "bold"), relief="solid", bd=1, command=clear_all).grid(row=r, column=c, padx=5, pady=4)
    else:
        tk.Button(frame, text=text, width=14, bg="#A8E6A1", fg="#1B4D1B", font=("Arial", 11, "bold"), relief="solid", bd=1, command=lambda o=op: calculate(o)).grid(row=r, column=c, padx=5, pady=4)

win.mainloop()