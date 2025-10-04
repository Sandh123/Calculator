import tkinter as tk
import math

def click(event):
    text = event.widget.cget("text")
    current = screen.get()

    try:
        if text == "=":
            result = str(eval(current.replace("^", "**")))
            screen.set(result)
        elif text == "C":
            screen.set("")
        elif text == "CE":
            screen.set(current[:-1])
        elif text == "√":
            if current:
                screen.set(str(math.sqrt(float(current))))
        elif text == "x²":
            if current:
                screen.set(str(float(current)**2))
        elif text == "%":
            if current:
                screen.set(str(float(current)/100))
        else:
            screen.set(current + text)
    except:
        screen.set("Error")

root = tk.Tk()
root.title(" Calculator ver 2")

screen = tk.StringVar()

entry = tk.Entry(root, textvar=screen, font="Arial 20", bd=5, relief=tk.RIDGE, justify='right')
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

buttons = [
    ['7', '8', '9', '/', 'CE'],
    ['4', '5', '6', '*', '√'],
    ['1', '2', '3', '-', 'x²'],
    ['0', '.', '=', '+', '%'],
    ['C', '^']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for char in row:
        button = tk.Button(frame, text=char, font="Arial 18", relief=tk.RIDGE, bd=3)
        button.pack(side='left', expand=True, fill='both')
        button.bind("<Button-1>", click)

root.mainloop()
