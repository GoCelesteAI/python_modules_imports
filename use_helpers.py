# Use Helpers - Three Import Styles

# Style 1: import module
print("=== Import Module ===")
import helpers
print(f"  {helpers.greet('Alice')}")
print(f"  Area: {helpers.calculate_area(10, 5)}")

print()

# Style 2: from module import
print("=== From Import ===")
from helpers import celsius_to_fahrenheit, format_currency
print(f"  100C = {celsius_to_fahrenheit(100)}F")
print(f"  Price: {format_currency(9999.99)}")

print()

# Style 3: import with alias
print("=== Import As ===")
from helpers import calculate_area as area
from helpers import PI
print(f"  Room: {area(12, 8)} sq ft")
print(f"  PI constant: {PI}")
