# Python Modules & Imports

Code examples from **Python Tutorial - Lesson 17: Modules & Imports**.

## Files

### Import Basics
- `import_basics.py` - Using built-in modules: `math`, `random`, `datetime`, `os`, `platform`

### Custom Modules
- `helpers.py` - Custom module with utility functions
- `use_helpers.py` - Three import styles: `import`, `from...import`, `import...as`

### Mini Project: Unit Converter
- `converter.py` - Reusable conversion module (temperature, weight, distance)
- `unit_converter.py` - Main script using the converter module

## How to Run

```bash
# Import basics
python3 import_basics.py

# Custom modules (run from same directory)
python3 use_helpers.py

# Unit converter
python3 unit_converter.py
```

## Topics Covered
- `import` to load modules
- `from...import` to import specific functions
- `as` to create aliases
- Creating custom modules
- `__name__` guard for reusable code
- `dir()` to explore module contents
