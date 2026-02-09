# Unit Converter - Mini Project

from converter import (
  celsius_to_fahrenheit,
  fahrenheit_to_celsius,
  kg_to_pounds,
  pounds_to_kg,
  km_to_miles,
  miles_to_km
)

# Temperature conversions
print("=== Temperature ===")
temps = [0, 25, 100]
for c in temps:
  f = celsius_to_fahrenheit(c)
  print(f"  {c}C = {f:.1f}F")

print()

# Weight conversions
print("=== Weight ===")
weights = [1, 5, 70]
for kg in weights:
  lbs = kg_to_pounds(kg)
  print(f"  {kg}kg = {lbs:.1f}lbs")

print()

# Distance conversions
print("=== Distance ===")
distances = [1, 5, 42.195]
for km in distances:
  mi = km_to_miles(km)
  print(f"  {km}km = {mi:.2f}mi")
