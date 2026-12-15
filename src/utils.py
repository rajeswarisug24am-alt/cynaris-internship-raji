def calculate_average(marks: list[int]) -> float:
    """
    Calculate the average of a list of marks.

    Args:
        marks: List of student marks.

    Returns:
        Average mark as a float.

    Raises:
        ValueError: If the marks list is empty.
    """
    if not marks:
        raise ValueError("Marks list cannot be empty")

    total = sum(marks)
    return total / len(marks)
