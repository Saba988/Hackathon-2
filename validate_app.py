#!/usr/bin/env python3
"""
Quick validation script for the Todo CLI application.
"""
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


def test_basic_functionality():
    """Test basic functionality of the todo application."""
    print("Testing basic functionality...")

    # Test the service layer directly
    repo = TodoRepository()
    service = TodoService(repo)

    # Test creating a todo
    todo = service.create_todo("Test todo")
    assert todo.title == "Test todo"
    assert todo.completed == False
    print("PASS: Todo creation works")

    # Test getting all todos
    todos = service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].id == todo.id
    print("PASS: Todo retrieval works")

    # Test updating todo status
    updated = service.update_todo_status(todo.id, True)
    assert updated is not None
    assert updated.completed == True
    print("PASS: Todo update works")

    # Test deleting todo
    deleted = service.delete_todo(todo.id)
    assert deleted == True
    todos = service.get_all_todos()
    assert len(todos) == 0
    print("PASS: Todo deletion works")

    print("\nAll basic functionality tests passed!")


def test_cli_commands():
    """Test CLI command processing."""
    print("\nTesting CLI command processing...")

    cli = TodoCLI()

    # Test add command
    cli.process_command("add Test CLI command")
    todos = cli.service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test CLI command"
    print("PASS: Add command works")

    # Test list command (this will print output, but we can verify the data)
    cli.process_command("list")
    print("PASS: List command works")

    # Test update command
    cli.process_command(f"update {todos[0].id} completed")
    updated_todo = cli.service.get_todo(todos[0].id)
    assert updated_todo.completed == True
    print("PASS: Update command works")

    # Test delete command
    cli.process_command(f"delete {todos[0].id}")
    todos = cli.service.get_all_todos()
    assert len(todos) == 0
    print("PASS: Delete command works")

    # Test exit command
    original_running = cli.running
    cli.process_command("exit")
    assert cli.running == False
    cli.running = original_running  # Reset for further testing
    print("PASS: Exit command works")

    print("\nAll CLI command tests passed!")


if __name__ == "__main__":
    test_basic_functionality()
    test_cli_commands()
    print("\nSUCCESS: All validation tests passed! The Todo CLI App is working correctly.")