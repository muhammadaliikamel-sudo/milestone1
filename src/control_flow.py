"""
control_flow.py

This module demonstrates control flow concepts:
- if / elif / else
- for loops
- while loops
"""

from typing import List


def classify_number(number: int) -> str:
    """
    Classify a number as positive, negative, or zero.

    Args:
        number (int): The number to classify.

    Returns:
        str: Classification result.
    """
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


def sum_numbers(numbers: List[int]) -> int:
    """
    Calculate the sum of a list of numbers using a for loop.

    Args:
        numbers (List[int]): List of integers.

    Returns:
        int: Sum of all numbers.
    """
    total: int = 0

    for num in numbers:
        total += num

    return total


def countdown(start: int) -> None:
    """
    Print a countdown using a while loop.

    Args:
        start (int): Starting number.
    """
    current: int = start

    while current > 0:
        print(current)
        current -= 1

    print("Done!")


if __name__ == "__main__":
    print(classify_number(10))
    print(classify_number(-3))
    print(classify_number(0))

    numbers_list: List[int] = [1, 2, 3, 4, 5]
    print("Sum:", sum_numbers(numbers_list))

    countdown(5)
