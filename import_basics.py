# Import Basics

# import math module
print("=== Math Module ===")
import math
print(f"  sqrt(144) = {math.sqrt(144)}")
print(f"  pi = {math.pi:.4f}")
print(f"  ceil(3.2) = {math.ceil(3.2)}")
print(f"  floor(3.8) = {math.floor(3.8)}")

print()

# from ... import specific functions
print("=== Random Functions ===")
from random import randint, choice
print(f"  randint(1, 10) = {randint(1, 10)}")
fruits = ["apple", "banana", "cherry"]
print(f"  choice({fruits}) = {choice(fruits)}")

print()

# import with alias
print("=== Datetime Alias ===")
import datetime as dt
now = dt.datetime.now()
print(f"  Today: {now.strftime('%Y-%m-%d')}")
print(f"  Time: {now.strftime('%H:%M:%S')}")

print()

# multiple imports
print("=== System Info ===")
import os
import platform
print(f"  OS: {platform.system()}")
print(f"  Python: {platform.python_version()}")
print(f"  Current dir: {os.getcwd()}")

print()

# exploring modules
print("=== Exploring math ===")
funcs = [f for f in dir(math) if not f.startswith("_")]
print(f"  Functions: {funcs[:8]}")
print(f"  Total: {len(funcs)} functions")
