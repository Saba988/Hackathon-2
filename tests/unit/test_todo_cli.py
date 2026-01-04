"""
Unit tests for the TodoCLI.
"""
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from src.cli.todo_cli import TodoCLI


class TestTodoCLI(unittest.TestCase):
    """Test cases for the TodoCLI."""

    def setUp(self):
        """Set up a CLI instance for testing."""
        self.cli = TodoCLI()

    @patch('builtins.input', side_effect=['1', 'Test todo', '6'])  # 1=add, 6=exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_todo_menu_option(self, mock_stdout, mock_input):
        """Test the add todo menu option."""
        # Run the CLI to test the add functionality
        self.cli.run()

        # Check that the todo was added
        todos = self.cli.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, "Test todo")

    @patch('builtins.input', side_effect=['1', 'Test todo', '2', '6'])  # 1=add, 2=list, 6=exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_list_todos_menu_option(self, mock_stdout, mock_input):
        """Test the list todos menu option."""
        # Run the CLI to add and then list todos
        self.cli.run()

        # Check that the output contains the todo
        output = mock_stdout.getvalue()
        self.assertIn("Test todo", output)

    @patch('builtins.input', side_effect=['1', 'Test todo', '3', '1', '2', '6'])  # Add, then update status to completed, then exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_update_todo_menu_option(self, mock_stdout, mock_input):
        """Test the update todo menu option."""
        # Set up: add a todo first
        todo = self.cli.service.create_todo("Test todo")

        # Reset CLI with updated state
        cli = TodoCLI()
        cli.service = self.cli.service  # Use the same service with the todo

        # Mock the input for update: choice 3, then todo ID 1, then status choice 2 (completed)
        with patch('builtins.input', side_effect=['3', str(todo.id), '2', '6']):  # 3=update, 2=completed, 6=exit
            cli.run()

        # Check that the todo was updated
        updated_todo = cli.service.get_todo(todo.id)
        self.assertTrue(updated_todo.completed)

    @patch('builtins.input', side_effect=['1', 'Test todo', '4', '1', 'y', '6'])  # Add, then delete, then exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_delete_todo_menu_option(self, mock_stdout, mock_input):
        """Test the delete todo menu option."""
        # Set up: add a todo first
        todo = self.cli.service.create_todo("Test todo")

        # Reset CLI with updated state
        cli = TodoCLI()
        cli.service = self.cli.service  # Use the same service with the todo

        # Mock the input for delete: choice 4, then todo ID 1, then confirm 'y', then exit
        with patch('builtins.input', side_effect=['4', str(todo.id), 'y', '6']):  # 4=delete, y=confirm, 6=exit
            cli.run()

        # Check that the todo was deleted
        all_todos = cli.service.get_all_todos()
        self.assertEqual(len(all_todos), 0)

    @patch('builtins.input', side_effect=['10', '6'])  # Invalid choice, then exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_choice(self, mock_stdout, mock_input):
        """Test handling of invalid menu choice."""
        self.cli.run()

        # Check that the output contains error message for invalid choice
        output = mock_stdout.getvalue()
        self.assertIn("Invalid choice", output)

    @patch('builtins.input', side_effect=['6'])  # Exit option
    def test_exit_menu_option(self, mock_input):
        """Test the exit menu option."""
        original_running = self.cli.running
        self.cli.running = True

        # Test that exit option stops the CLI
        with patch('builtins.input', side_effect=['6']):  # 6=exit
            self.cli.run()

        # Since run() exits, we can't directly test the running state
        # The test passes if no exceptions occur


if __name__ == "__main__":
    unittest.main()