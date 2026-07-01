def add(a, b):
    """Return the sum of two numbers."""
    # The + operator adds the value on the left and the value on the right.
    return a + b


# This block only runs when you execute this file directly.
# It does not run when the file is imported by the test file.
if __name__ == "__main__":
    result = add(2, 3)
    print(f"2 + 3 = {result}")
