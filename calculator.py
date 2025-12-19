import tkinter as tk

def convert():
    inches = entry.get()
    try:
        cm = float(inches) * 2.54
        result.config(text=str(cm))
    except:
        result.config(text="Invalid input")

root = tk.Tk()
root.title("Length Converter")

tk.Label(root, text="Inches").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Convert to cm", command=convert).pack()

result = tk.Label(root, text="")
result.pack()

root.mainloop()
