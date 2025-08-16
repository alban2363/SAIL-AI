"""
string_operations.py

A module for performing various string operations.

Functions:
    - concatenate(str1, str2): Concatenate two strings.
    - reverse_string(s): Reverse a given string.
    - to_uppercase(s): Convert a string to uppercase.
    - count_vowels(s): Count the number of vowels in a string.

Example usage:
    result = concatenate("Hello", "World")  # result is "HelloWorld"
    result = reverse_string("Hello")  # result is "olleH"
    result = to_uppercase("hello")  # result is "HELLO"
    result = count_vowels("hello")  # result is 2
"""

def concatenate(str1, str2):
    """
    Concatenate two strings.

    Parameters:
    str1 (str): The first string.
    str2 (str): The second string.

    Returns:
    str: The concatenated string.
    """
    return str1 + str2

def reverse_string(s):
    """
    Reverse a given string.

    Parameters:
    s (str): The string to be reversed.

    Returns:
    str: The reversed string.
    """
    return s[::-1]

def to_uppercase(s):
    """
    Convert a string to uppercase.

    Parameters:
    s (str): The string to be converted.

    Returns:
    str: The string in uppercase.
    """
    return s.upper()

def count_vowels(s):
    """
    Count the number of vowels in a string.

    Parameters:
    s (str): The string to be analyzed.

    Returns:
    int: The number of vowels in the string.
    """
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char in vowels)


    