import tkinter as tk
import math

# Function
def calculate():
    try:
        num = float(entry.get())
        op = operation.get()

        if op == "sqrt":
            result = math.sqrt(num)
        elif op == "sin":
            result = math.sin(math.radians(num))
        elif op == "cos":
            result = math.cos(math.radians(num))
        elif op == "tan":
            result = math.tan(math.radians(num))
        elif op == "log":
            result = math.log10(num)
        else:
            result = "Select Operation"

        result_label.config(text="Result: " + str(result))

    except:
        result_label.config(text="Invalid Input")

# Window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("350x300")

# Heading
tk.Label(root, text="Scientific Calculator",
         font=("Arial", 16, "bold")).pack(pady=10)

# Number Input
tk.Label(root, text="Enter Number").pack()
entry = tk.Entry(root)
entry.pack()

# Operation Selection
tk.Label(root, text="Select Operation").pack()

operation = tk.StringVar()
operation.set("sqrt")

tk.OptionMenu(root, operation,
              "sqrt", "sin", "cos", "tan", "log").pack()

# Calculate Button
tk.Button(root, text="Calculate",
          command=calculate).pack(pady=10)

# Result
result_label = tk.Label(root, text="Result:",
                        font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()