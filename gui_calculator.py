#A tkinter based GUI calculator that uses functions from calculator_functions.py.
#Demonstrates seperation of concerns: logic is in calculator_functions.py, while this file handles user interface and event handling.
import tkinter as tk
import calculator_functions as calc #imports the math functions

def click(symbol):
  """Insert the clicked button symbol into the entry field."""
  entry.insert(tk.END, symbol)

def clear():
  """Clears the entry field"""
  entry.delete(0, tk.END)

def calculate():
  """Evaluates the expression in the entry field. Uses functions from calculator_functions.py for math operations."""
  expression = entry.get()
  try:
    if "+" in expression:
            # Detects operator and splits input into 2 numbers. 
            x, y = expression.split("+")
            result = calc.add(float(x), float(y))
        elif "-" in expression:
            x, y = expression.split("-")
            result = calc.subtract(float(x), float(y))
        elif "*" in expression:
            x, y = expression.split("*")
            result = calc.multiply(float(x), float(y))
        elif "/" in expression:
            x, y = expression.split("/")
            result = calc.divide(float(x), float(y))
        else:
            result = "Error"
          
        #Display the result  
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception: #Handles invalid input
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

#Start of GUI to create a main window
root = tk.Tk()
root.title("Calculator")

#Entry field for input and results
entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4)

#Button layout (text, row, column)
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
]

#Create buttons and place them in grid
for (text,r,c) in buttons:
  if text == "=":
    b = tk.Button(root, text=text, command=calculate, width=5, height=2)
  else:
    b = tk.Button(root, text=text, command=lambda t=text: click(t), width=5, height=2)
  b.grid(row=r, column=c)

#Clear button
tk.Button(root, text="C", command=clear, width=5, height=2).grid(row=4, column=3)
#Runs the GUI event loop
root.mainloop()



              
