"""
Unit tests for the Todo model.
"""
import unittest
from src.models.todo import Todo


class TestTodo(unittest.TestCase):
    """Test cases for the Todo model."""

    def test_todo_initialization(self):
        """Test that a Todo is initialized correctly."""
        todo = Todo(id=1, title="Test todo", completed=False)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test todo")
        self.assertEqual(todo.completed, False)

    def test_todo_str_representation(self):
        """Test the string representation of a Todo."""
        todo = Todo(id=1, title="Test todo", completed=False)
        self.assertEqual(str(todo), "[1] Test todo (pending)")

        todo.completed = True
        self.assertEqual(str(todo), "[1] Test todo (completed)")

    def test_todo_repr_representation(self):
        """Test the developer-friendly representation of a Todo."""
        todo = Todo(id=1, title="Test todo", completed=True)
        expected = "Todo(id=1, title='Test todo', completed=True)"
        self.assertEqual(repr(todo), expected)

    def test_todo_to_dict(self):
        """Test converting a Todo to dictionary."""
        todo = Todo(id=1, title="Test todo", completed=True)
        expected_dict = {
            "id": 1,
            "title": "Test todo",
            "completed": True
        }
        self.assertEqual(todo.to_dict(), expected_dict)

    def test_todo_from_dict(self):
        """Test creating a Todo from dictionary."""
        data = {
            "id": 1,
            "title": "Test todo",
            "completed": True
        }
        todo = Todo.from_dict(data)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test todo")
        self.assertEqual(todo.completed, True)


if __name__ == "__main__":
    unittest.main()