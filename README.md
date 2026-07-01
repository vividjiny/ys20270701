# Git Practice Python Calculator

This is a tiny Python project for practicing basic Git commands.

## Files

- `calculator.py`: Contains simple `add(a, b)` and `subtract(a, b)` functions.
- `test_calculator.py`: Contains tests for the calculator functions.

## Usage example

You can import the functions and use them in another Python file:

```python
from calculator import add, subtract

print(add(2, 3))       # 5
print(subtract(5, 2))  # 3
```

## How to run the test

Run this command in the project folder:

```bash
python -m pytest
```

If `pytest` is not installed yet, install it first:

```bash
python -m pip install pytest
```

After installing `pytest`, run the test command again:

```bash
python -m pytest
```
