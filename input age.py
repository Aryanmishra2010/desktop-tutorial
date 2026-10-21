import tkinter as tk
def press(key):
    entry.insert(tk.END, key)
def clear():
    entry.delete(0, "end")
def calculate():
    try:
        result = eval(entry.get()) # type: ignore
        clear()
        entry.insert(tk.END, str(result))
    except Exception as e:
        clear()
        entry.insert(tk.END, "Error")
        
root = tk.Tk()
root.title("standard calculator")
root.geometry("300x400")

entry = tk.Entry(root, width=25, font=("Arial", 14), bd=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]

for (text, row, col) in buttons:
    if text =='=':
        btn = tk.Button(root, text= text, width=5, height=2, font=("Arial", 14), command=calculate)
    else:
        btn =tk.Button(root,text=text, width=5, height=2, font=("Arial", 14), command=lambda  t=text:  press(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

def clear():
    entry.delete(0, "end")

clear_btn = tk.Button(root, text="C", width=22, height=2, font=("Arial", 14), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()