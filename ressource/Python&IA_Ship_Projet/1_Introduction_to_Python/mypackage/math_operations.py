"""
math_operations.py

A simple calculator module for basic arithmetic operations.

Functions:
    - add(a, b): Add two numbers.
    - subtract(a, b): Subtract the second number from the first number.

Example usage:
    result = add(5, 3)  # result is 8
    result = subtract(5, 3)  # result is 2
"""

def add(a, b):
    """
    Add two numbers.

    Parameters:
    a (int or float): The first number.
    b (int or float): The second number.

    Returns:
    int or float: The sum of the two numbers.
    """
    c = a + b
    return c

def subtract(a, b):
    """
    Subtract the second number from the first number.

    Parameters:
    a (int or float): The first number.
    b (int or float): The second number.

    Returns:
    int or float: The difference of the two numbers.
    """
    c = a - b
    return c
