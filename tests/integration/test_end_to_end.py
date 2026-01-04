"""
Integration tests for the Todo CLI application.
"""
import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


class TestEndToEnd(unittest.TestCase):
    """End-to-end integration tests for the Todo application."""

    def setUp(self):
        """Set up a fresh application for each test."""
        self.cli = TodoCLI()
        # Clear any existing todos
        # Note: In a real scenario, we might want to use a test-specific repository

    def test_full_workflow(self):
        """Test the complete workflow: add, list, update, delete."""
        # Add a few todos
        todo1 = self.cli.service.create_todo("Buy groceries")
        todo2 = self.cli.service.create_todo("Clean the house")

        # Verify they were added
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "Buy groceries")
        self.assertEqual(todos[1].title, "Clean the house")
        self.assertFalse(todos[0].completed)
        self.assertFalse(todos[1].completed)

        # Update one todo to completed
        updated = self.cli.service.update_todo_status(todo1.id, True)
        self.assertIsNotNone(updated)
        self.assertTrue(updated.completed)

        # Verify the update
        retrieved = self.cli.service.get_todo(todo1.id)
        self.assertTrue(retrieved.completed)

        # Delete one todo
        deleted = self.cli.service.delete_todo(todo2.id)
        self.assertTrue(deleted)

        # Verify the deletion
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].id, todo1.id)

    def test_menu_integration(self):
        """Test that menu options work correctly through the CLI."""
        # Test adding a todo through the service layer (simulating menu option 1)
        todo = self.cli.service.create_todo("Test integration")
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, "Test integration")

        # Test getting all todos (simulating menu option 2)
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 1)

        # Test updating todo status (simulating menu option 3)
        updated = self.cli.service.update_todo_status(todos[0].id, True)
        self.assertIsNotNone(updated)
        self.assertTrue(updated.completed)

        # Test deleting todo (simulating menu option 4)
        deleted = self.cli.service.delete_todo(todos[0].id)
        self.assertTrue(deleted)
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 0)

    def test_error_handling_integration(self):
        """Test error handling across the application layers."""
        # Try to update a non-existent todo
        result = self.cli.service.update_todo_status(999, True)
        self.assertIsNone(result)

        # Try to delete a non-existent todo
        result = self.cli.service.delete_todo(999)
        self.assertFalse(result)

        # Test that the CLI handles invalid inputs gracefully through service layer
        # The menu system handles input validation in the CLI methods


if __name__ == "__main__":
    unittest.main()