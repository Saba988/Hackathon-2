"""
Unit tests for the TodoService.
"""
import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService


class TestTodoService(unittest.TestCase):
    """Test cases for the TodoService."""

    def setUp(self):
        """Set up a service with a fresh repository for each test."""
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)

    def test_create_todo(self):
        """Test creating a new todo."""
        todo = self.service.create_todo("Test todo")
        self.assertEqual(todo.title, "Test todo")
        self.assertEqual(todo.completed, False)
        self.assertIsNotNone(todo.id)

        # Verify the todo is in the repository
        all_todos = self.service.get_all_todos()
        self.assertEqual(len(all_todos), 1)
        self.assertEqual(all_todos[0].title, "Test todo")

    def test_create_todo_empty_title(self):
        """Test creating a todo with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.create_todo("")

        with self.assertRaises(ValueError):
            self.service.create_todo("   ")

    def test_get_all_todos(self):
        """Test retrieving all todos."""
        # Create some todos
        self.service.create_todo("Todo 1")
        self.service.create_todo("Todo 2")

        all_todos = self.service.get_all_todos()
        self.assertEqual(len(all_todos), 2)

    def test_get_todo(self):
        """Test retrieving a specific todo."""
        created_todo = self.service.create_todo("Test todo")

        retrieved = self.service.get_todo(created_todo.id)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.title, "Test todo")

        # Test with non-existent ID
        not_found = self.service.get_todo(999)
        self.assertIsNone(not_found)

    def test_update_todo_status(self):
        """Test updating a todo's status."""
        todo = self.service.create_todo("Test todo")
        self.assertFalse(todo.completed)

        # Update to completed
        updated = self.service.update_todo_status(todo.id, True)
        self.assertIsNotNone(updated)
        self.assertTrue(updated.completed)

        # Verify the update in the service
        retrieved = self.service.get_todo(todo.id)
        self.assertTrue(retrieved.completed)

        # Test updating non-existent todo
        result = self.service.update_todo_status(999, True)
        self.assertIsNone(result)

    def test_delete_todo(self):
        """Test deleting a todo."""
        todo = self.service.create_todo("Test todo")

        # Verify todo exists
        self.assertIsNotNone(self.service.get_todo(todo.id))

        # Delete the todo
        result = self.service.delete_todo(todo.id)
        self.assertTrue(result)

        # Verify todo no longer exists
        self.assertIsNone(self.service.get_todo(todo.id))

        # Test deleting non-existent todo
        result = self.service.delete_todo(999)
        self.assertFalse(result)

    def test_validate_todo_title(self):
        """Test validating todo titles."""
        # Valid titles
        self.assertTrue(self.service.validate_todo_title("Valid title"))
        self.assertTrue(self.service.validate_todo_title("A"))

        # Invalid titles
        self.assertFalse(self.service.validate_todo_title(""))
        self.assertFalse(self.service.validate_todo_title("   "))
        self.assertFalse(self.service.validate_todo_title(None))


if __name__ == "__main__":
    unittest.main()