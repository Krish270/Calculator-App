def add (x, y): return x + y
def subtract (x, y): return x - y
def multiply (x, y): return x * y
def divide (x, y):
  try:
    return x / y
  except ZeroDivisionError:
    return "Error you cant divide by 0!"

while True:
  print("\nOptions: + - * / or q to quit")
  choice = input("Enter operation: ")
  if choice == "q":
      break
  x = float(input("Enter first number: "))
  y = float(input("Enter second number: "))

  if choice == "+":
    print("Result:", add(x,y))
  elif choice == "-":
    print("Result:", subtract(x,y))
  elif choice == "*":
    print("Result:", multiply(x,y))
  elif choice == "/":
    print("Result:", divide(x,y))
  else:
    print("Invalid choice")
    
  
