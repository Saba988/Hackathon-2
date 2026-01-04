"""
In-memory todo repository
Manages storage and retrieval of todos in memory.
"""
from typing import List, Optional
from ..models.todo import Todo


class TodoRepository:
    """In-memory repository for managing todos."""

    def __init__(self):
        """Initialize the repository with an empty list of todos."""
        self._todos: List[Todo] = []
        self._next_id = 1

    def add(self, todo: Todo) -> Todo:
        """
        Add a new todo to the repository.

        Args:
            todo: The todo to add

        Returns:
            The added todo with assigned ID
        """
        if todo.id is None:
            todo.id = self._next_id
            self._next_id += 1
        elif todo.id >= self._next_id:
            self._next_id = todo.id + 1

        self._todos.append(todo)
        return todo

    def get_all(self) -> List[Todo]:
        """
        Retrieve all todos from the repository.

        Returns:
            List of all todos
        """
        return self._todos.copy()

    def get_by_id(self, id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by its ID.

        Args:
            id: The ID of the todo to retrieve

        Returns:
            The todo if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == id:
                return todo
        return None

    def update(self, todo: Todo) -> Optional[Todo]:
        """
        Update an existing todo in the repository.

        Args:
            todo: The updated todo

        Returns:
            The updated todo if successful, None if todo doesn't exist
        """
        for i, existing_todo in enumerate(self._todos):
            if existing_todo.id == todo.id:
                self._todos[i] = todo
                return todo
        return None

    def delete(self, id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            id: The ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo not found
        """
        for i, todo in enumerate(self._todos):
            if todo.id == id:
                del self._todos[i]
                return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new todo.

        Returns:
            The next available ID
        """
        return self._next_id