import tkinter as tk

def click(symbol):
  entry.insert(tk.END, symbol)

def clear():
  entry.delete(0, tk.END)

def calculate():
  try:
    result = eval(entry.get())
    entry.delete(0, tk.END)
    entry.insert(tk.END, str(result))
  except:
    entry.delete(0, tk.END)
    entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
]

for (text,r,c) in buttons:
  if text == "=":
    b = tk.Button(root, text=text, command=calculate, width=5, height=2)
  else:
    b = tk.Button(root, text=text, command=lambda t=text: click(t), width=5, height=2)
  b.grid(row=r, column=c)

tk.Button(root, text="C", command=clear, width=5, height=2).grid(row=4, column=3)
root.mainloop()



              
