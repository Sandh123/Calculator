
import tkinter as tk

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero"
    return x / y

def click(event):
    text = event.widget.cget("text")
    current = screen.get()

    if text == "=":
        try:
            # Evaluate the expression safely
            if "+" in current:
                x, y = map(float, current.split("+"))
                screen.set(add(x, y))
            elif "-" in current:
                x, y = map(float, current.split("-"))
                screen.set(subtract(x, y))
            elif "*" in current:
                x, y = map(float, current.split("*"))
                screen.set(multiply(x, y))
            elif "/" in current:
                x, y = map(float, current.split("/"))
                screen.set(divide(x, y))
            else:
                screen.set(current)
        except:
            screen.set("Error")
    elif text == "C":
        screen.set("")
    else:
        screen.set(current + text)

# Create main window
root = tk.Tk()
root.title("Calculator")

screen = tk.StringVar()

entry = tk.Entry(root, textvar=screen, font="Arial 20", bd=5, relief=tk.RIDGE, justify='right')
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
    ['C']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for char in row:
        button = tk.Button(frame, text=char, font="Arial 18", relief=tk.RIDGE, bd=3)
        button.pack(side='left', expand=True, fill='both')
        button.bind("<Button-1>", click)

root.mainloop()
