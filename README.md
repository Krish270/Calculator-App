#Simple Python Calculator

A simple calculator project in Python that demonstrates **seperation of concerns**
The calculator has **2 interfaces**

1. **GUI Version** using Tkinter
2. **Command-Line Interface (CLI) Version**

All mathematical operations are implemented in a seperate file 'calculator_functions.py' to keep the **logic seperate from the interface**.

---

##Features

- Supports basic arithmetic operations: **Addition (+), Subtraction (-), Multiplication (*), Division (/)**
- Handles **decimal numbers** and **negative numbers**
- Error handling for wrong inputs (quite happy about this)
- GUI version with buttons for numbers and operations
- CLI version with a simple text-based interface

---

## Installation

1. Make sure you have **Python3** installed.
2. Clone or download this repository:

'''bash
git clone https://github.com/yourusername/calculator-app.git
cd calculator-app

(No external dependancies are required as Tkinter comes with standard Python)

**GUI VERSION**
Run this line on GitBash, WindowPowershell etc..

python calculator_gui.py

**CLI VERSION**

Run this line on GitBash, WindowPowershell etc..

python cli_calculator.py

Example:
<img width="344" height="128" alt="image" src="https://github.com/user-attachments/assets/e020bda9-dfed-4d9e-85cb-15089aa0ea78" />

**THIS PROJECT IS OPEN SOURCE AND AVAILABLE UNDER THE MIT LICENSE**
