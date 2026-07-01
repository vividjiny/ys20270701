def add(a, b):
    """Return the sum of two numbers."""
    # The + operator adds the value on the left and the value on the right.
    return a + b


def subtract(a, b):
    """Return the result of subtracting b from a."""
    # The - operator subtracts the value on the right from the value on the left.
    return a - b


# This block only runs when you execute this file directly.
# It does not run when the file is imported by the test file.
if __name__ == "__main__":
    add_result = add(2, 3)
    subtract_result = subtract(5, 2)
    print(f"2 + 3 = {add_result}")
    print(f"5 - 2 = {subtract_result}")
