"""
Todo service
Business logic layer for todo operations.
"""
from typing import List, Optional
from ..models.todo import Todo
from ..repositories.todo_repository import TodoRepository


class TodoService:
    """Service layer for todo business logic."""

    def __init__(self, repository: TodoRepository):
        """
        Initialize the service with a repository.

        Args:
            repository: The repository to use for data storage
        """
        self.repository = repository

    def create_todo(self, title: str) -> Todo:
        """
        Create a new todo with the given title.

        Args:
            title: The title of the new todo

        Returns:
            The created todo with assigned ID and default status of pending

        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty")

        # Create todo with next available ID and default to pending status
        next_id = self.repository.get_next_id()
        todo = Todo(id=next_id, title=title.strip(), completed=False)
        return self.repository.add(todo)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            List of all todos
        """
        return self.repository.get_all()

    def get_todo(self, id: int) -> Optional[Todo]:
        """
        Get a specific todo by ID.

        Args:
            id: The ID of the todo to retrieve

        Returns:
            The todo if found, None if not found
        """
        return self.repository.get_by_id(id)

    def update_todo_status(self, id: int, completed: bool) -> Optional[Todo]:
        """
        Update the completion status of a todo.

        Args:
            id: The ID of the todo to update
            completed: The new completion status

        Returns:
            Updated todo if successful, None if todo not found
        """
        todo = self.repository.get_by_id(id)
        if todo:
            todo.completed = completed
            return self.repository.update(todo)
        return None

    def delete_todo(self, id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            id: The ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo not found
        """
        return self.repository.delete(id)

    def validate_todo_title(self, title: str) -> bool:
        """
        Validate that the title is acceptable.

        Args:
            title: The title to validate

        Returns:
            True if title is valid, False otherwise
        """
        return bool(title and title.strip())