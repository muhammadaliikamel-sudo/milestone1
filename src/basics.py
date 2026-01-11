"""
basics.py

This module demonstrates basic Python variables and data types.
"""

# Variables with type hints
name: str = "Muhammed Ali"
age: int = 23
height: float = 180.5
is_student: bool = False


def describe_person(
    name: str,
    age: int,
    height: float,
    is_student: bool
) -> str:
    """
    Return a descriptive sentence about a person.

    Args:
        name (str): Person's name.
        age (int): Person's age.
        height (float): Person's height in meters.
        is_student (bool): Whether the person is a student.

    Returns:
        str: Description sentence.
    """
    student_status: str = "a student" if is_student else "not a student"

    return (
        f"My name is {name}, I am {age} years old, "
        f"{height} cm tall, and I am {student_status}.  "
    )


if __name__ == "__main__":
    description: str = describe_person(
        name=name,
        age=age,
        height=height,
        is_student=is_student,
    )

    print(description)
