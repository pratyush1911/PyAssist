
import tkinter as tk
def on_button_click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except Exception as e:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "C":
        entry.delete(0, tk.END) 
    else:
        entry.insert(tk.END, text)  

root = tk.Tk()
root.title("Calculator")
entry = tk.Entry(root, width=16, font=("Arial", 24), borderwidth=2, relief="solid")
entry.pack(fill=tk.BOTH, expand=True)
button_frame = tk.Frame(root)
button_frame.pack()

buttons = [
    '7', '8', '9', '/', 
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', 'C', '=', '+'
]
row= 1
col = 0
for button_text in buttons:
    button = tk.Button(button_frame, text=button_text, font=("Helvetica", 18), width=4, height=2)
    button.grid(row=row, column=col, padx=5, pady=5)
    button.bind("<Button-1>", on_button_click)
    col += 1
    if col > 3:
        col = 0
        row += 1

    button.bind("<Button-1>", on_button_click)

root.mainloop()
# This code creates a simple calculator GUI using Tkinter. It includes buttons for digits, basic




 