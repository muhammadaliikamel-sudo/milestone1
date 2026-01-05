"""
functions.py

This module demonstrates clean function design.
"""


def greet(name: str, language: str = "en") -> str:
    """
    Return a greeting message based on language.

    Args:
        name (str): Person's name.
        language (str): Language code ('en' or 'ar').

    Returns:
        str: Greeting message.
    """
    if language == "ar":
        return f"أهلاً {name}"
    return f"Hello {name}"


def calculate_discount(price: float, discount: float) -> float:
    """
    Calculate final price after discount.

    Args:
        price (float): Original price.
        discount (float): Discount percentage (0–100).

    Returns:
        float: Final price.
    """
    return price - (price * discount / 100)


if __name__ == "__main__":
    print(greet("Muhammed"))
    print(greet("Muhammed", language="ar"))

    final_price: float = calculate_discount(100.0, 15.0)
    print("Final price:", final_price)
