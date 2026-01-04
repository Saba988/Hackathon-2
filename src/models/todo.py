"""
Todo data model
Represents a single todo item with ID, title, and completion status.
"""


class Todo:
    """Represents a todo item with ID, title, and completion status."""

    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a Todo instance.

        Args:
            id: Unique identifier for the todo
            title: Description of the todo
            completed: Whether the todo is completed (default: False)
        """
        self.id = id
        self.title = title
        self.completed = completed

    def __str__(self):
        """String representation of the todo."""
        status = "completed" if self.completed else "pending"
        return f"[{self.id}] {self.title} ({status})"

    def __repr__(self):
        """Developer-friendly representation of the todo."""
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"

    def to_dict(self):
        """Convert the todo to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Todo instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            completed=data.get("completed", False)
        )