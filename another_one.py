import tkinter as tk
calculation = ""  # Global variable to store the current calculation

def add_to_calculate(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete(1.0, "end")
    text_result.insert(1.0, calculation)

def evaluate_expression():
    global calculation
    try:
        result = str(eval(calculation))
        calculation = result
        text_result.delete(1.0, "end")
        text_result.insert(1.0, calculation)
    except:
        clear_field()
        text_result.insert(1.0, "Error")

def clear_field():
    global calculation
    calculation = ""
    text_result.delete(1.0, "end")
    text_result.insert(1.0, calculation)

root = tk.Tk()
root.geometry("400x600")
root.title("Simple Calculator")
text_result = tk.Text(root, height=3, width=24, font=("Arial", 24))
text_result.grid(row=0, column=0, columnspan=4)

# Configure grid columns to expand evenly
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
    ('=', 5, 0, 4)
]

for btn in buttons:
    if btn[0] == '=':
        tk.Button(root, text=btn[0], width=4, height=2, font=("Arial", 18), command=evaluate_expression).grid(row=btn[1], column=btn[2], columnspan=btn[3], sticky="nsew")
    elif btn[0] == 'C':
        tk.Button(root, text=btn[0], width=4, height=2, font=("Arial", 18), command=clear_field).grid(row=btn[1], column=btn[2], sticky="nsew")
    else:
        tk.Button(root, text=btn[0], width=4, height=2, font=("Arial", 18), command=lambda x=btn[0]: add_to_calculate(x)).grid(row=btn[1], column=btn[2], sticky="nsew")

root.mainloop()