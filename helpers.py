# helpers.py - Custom Module

def greet(name):
  return f"Hello, {name}!"

def calculate_area(length, width):
  return length * width

def celsius_to_fahrenheit(celsius):
  return celsius * 9/5 + 32

def format_currency(amount):
  return f"${amount:,.2f}"

PI = 3.14159

if __name__ == "__main__":
  print("Testing helpers module:")
  print(f"  {greet('World')}")
  print(f"  Area: {calculate_area(5, 3)}")
  print(f"  72C = {celsius_to_fahrenheit(72)}F")
  print(f"  {format_currency(1234.5)}")
