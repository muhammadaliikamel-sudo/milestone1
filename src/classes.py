"""
classes.py

This module demonstrates basic OOP concepts.
"""


class User:
    """Represent a system user."""

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def is_adult(self) -> bool:
        """
        Check if the user is an adult.

        Returns:
            bool: True if age >= 18, else False.
        """
        return self.age >= 18

    def introduce(self) -> str:
        """
        Return a short introduction message.

        Returns:
            str: Introduction text.
        """
        return f"My name is {self.name} and I am {self.age} years old."


if __name__ == "__main__":
    user: User = User(name="Muhammed", age=25)

    print(user.introduce())
    print("Is adult:", user.is_adult())
