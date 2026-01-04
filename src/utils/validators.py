"""
Validators
Utility functions for input validation.
"""


def validate_todo_title(title: str) -> bool:
    """
    Validate that the todo title is acceptable.

    Args:
        title: The title to validate

    Returns:
        True if title is valid, False otherwise
    """
    return bool(title and title.strip())


def validate_todo_id(id: int) -> bool:
    """
    Validate that the todo ID is acceptable.

    Args:
        id: The ID to validate

    Returns:
        True if ID is valid, False otherwise
    """
    return isinstance(id, int) and id > 0


def is_valid_status(status: str) -> bool:
    """
    Validate that the status string is acceptable for todo completion.

    Args:
        status: The status string to validate

    Returns:
        True if status is valid, False otherwise
    """
    return status.lower() in ["completed", "pending", "done", "todo", "active", "finished"]