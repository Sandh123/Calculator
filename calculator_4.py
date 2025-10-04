import tkinter as tk
import math

def click(event):
    text = event.widget.cget("text")
    current = screen.get()

    try:
        if text == "=":
            expr = current.replace("^", "**").replace("√", "math.sqrt")
            expr = expr.replace("π", str(math.pi))
            expr = expr.replace("ln", "math.log")
            expr = expr.replace("log", "math.log10")

            while "!" in expr:
                idx = expr.index("!")
                num = ""
                i = idx-1
                while i >= 0 and (expr[i].isdigit() or expr[i]=="."):
                    num = expr[i]+num
                    i -= 1
                expr = expr[:i+1] + f"math.factorial({num})" + expr[idx+1:]

            expr = expr.replace("sin", "math.sin(math.radians")
            expr = expr.replace("cos", "math.cos(math.radians")
            expr = expr.replace("tan", "math.tan(math.radians")

            count = expr.count("math.radians")
            expr += ")"*count

            result = str(round(eval(expr), 6))
            screen.set(result)

        elif text == "C":
            screen.set("")
        elif text == "CE":
            screen.set(current[:-1])
        elif text == "x²":
            if current:
                screen.set(str(round(float(current)**2, 6)))
        elif text == "%":
            if current:
                screen.set(str(round(float(current)/100, 6)))
        elif text == "1/x":
            if current:
                screen.set(str(round(1/float(current), 6)))
        else:
            screen.set(current + text)

    except:
        screen.set("Error")

root = tk.Tk()
root.title("Advanced Scientific Calculator")
root.geometry("650x520")

screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 20", bd=5, relief=tk.RIDGE, justify='right')
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

buttons = [
    ['7', '8', '9', '/', 'CE', 'C'],
    ['4', '5', '6', '*', '(', ')'],
    ['1', '2', '3', '-', 'x²', '√'],
    ['0', '.', '=', '+', '%', '^'],
    ['sin', 'cos', 'tan', 'log', 'ln', '!'],
    ['π', '1/x']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for char in row:
        button = tk.Button(frame, text=char, font="Arial 16", relief=tk.RIDGE, bd=3)
        button.pack(side='left', expand=True, fill='both')
        button.bind("<Button-1>", click)

root.mainloop()
