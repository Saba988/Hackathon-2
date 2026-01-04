"""
Unit tests for the TodoRepository.
"""
import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository


class TestTodoRepository(unittest.TestCase):
    """Test cases for the TodoRepository."""

    def setUp(self):
        """Set up a fresh repository for each test."""
        self.repo = TodoRepository()

    def test_add_todo(self):
        """Test adding a todo to the repository."""
        todo = Todo(id=1, title="Test todo", completed=False)
        result = self.repo.add(todo)
        self.assertEqual(result.id, 1)
        self.assertEqual(result.title, "Test todo")
        self.assertEqual(result.completed, False)

        # Check that the todo is in the repository
        all_todos = self.repo.get_all()
        self.assertEqual(len(all_todos), 1)
        self.assertEqual(all_todos[0].id, 1)

    def test_get_all_todos(self):
        """Test retrieving all todos."""
        # Add some todos
        todo1 = Todo(id=1, title="Todo 1", completed=False)
        todo2 = Todo(id=2, title="Todo 2", completed=True)
        self.repo.add(todo1)
        self.repo.add(todo2)

        all_todos = self.repo.get_all()
        self.assertEqual(len(all_todos), 2)
        self.assertEqual(all_todos[0].id, 1)
        self.assertEqual(all_todos[1].id, 2)

    def test_get_by_id(self):
        """Test retrieving a todo by ID."""
        todo = Todo(id=1, title="Test todo", completed=False)
        self.repo.add(todo)

        retrieved = self.repo.get_by_id(1)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.id, 1)
        self.assertEqual(retrieved.title, "Test todo")

        # Test with non-existent ID
        not_found = self.repo.get_by_id(999)
        self.assertIsNone(not_found)

    def test_update_todo(self):
        """Test updating a todo."""
        todo = Todo(id=1, title="Original title", completed=False)
        self.repo.add(todo)

        # Update the todo
        updated_todo = Todo(id=1, title="Updated title", completed=True)
        result = self.repo.update(updated_todo)

        self.assertIsNotNone(result)
        self.assertEqual(result.title, "Updated title")
        self.assertEqual(result.completed, True)

        # Verify the update in the repository
        retrieved = self.repo.get_by_id(1)
        self.assertEqual(retrieved.title, "Updated title")
        self.assertEqual(retrieved.completed, True)

        # Test updating non-existent todo
        non_existent = Todo(id=999, title="Non-existent", completed=False)
        result = self.repo.update(non_existent)
        self.assertIsNone(result)

    def test_delete_todo(self):
        """Test deleting a todo."""
        todo = Todo(id=1, title="Test todo", completed=False)
        self.repo.add(todo)

        # Verify todo exists
        self.assertIsNotNone(self.repo.get_by_id(1))

        # Delete the todo
        result = self.repo.delete(1)
        self.assertTrue(result)

        # Verify todo no longer exists
        self.assertIsNone(self.repo.get_by_id(1))

        # Test deleting non-existent todo
        result = self.repo.delete(999)
        self.assertFalse(result)

    def test_get_next_id(self):
        """Test getting the next available ID."""
        # Initially should be 1
        self.assertEqual(self.repo.get_next_id(), 1)

        # Add a todo with ID 1
        todo = Todo(id=1, title="Test todo", completed=False)
        self.repo.add(todo)

        # Next ID should be 2
        self.assertEqual(self.repo.get_next_id(), 2)

        # Add another todo with auto ID
        new_todo = self.repo.add(Todo(id=None, title="Auto ID todo", completed=False))
        self.assertEqual(new_todo.id, 2)


if __name__ == "__main__":
    unittest.main()