"""
data_structures.py

This module demonstrates basic operations on Python data structures:
- list
- dict
"""

from typing import Dict, List


def get_average(numbers: List[int]) -> float:
    """
    Calculate the average of a list of numbers.

    Args:
        numbers (List[int]): List of integers.

    Returns:
        float: Average value.
    """
    if not numbers:
        return 0.0

    total: int = sum(numbers)
    return total / len(numbers)


def count_words(words: List[str]) -> Dict[str, int]:
    """
    Count occurrences of each word in a list.

    Args:
        words (List[str]): List of words.

    Returns:
        Dict[str, int]: Word count dictionary.
    """
    word_count: Dict[str, int] = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count


if __name__ == "__main__":
    numbers_list: List[int] = [10, 20, 30, 40]
    print("Average:", get_average(numbers_list))

    words_list: List[str] = ["python", "ai", "python", "rag", "ai"]
    print("Word count:", count_words(words_list))
