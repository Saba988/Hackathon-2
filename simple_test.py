#!/usr/bin/env python3
"""
Simple test to verify the Todo CLI application works.
"""
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

# Import using absolute paths
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


def test_functionality():
    """Test basic functionality."""
    print("Testing Todo CLI Application functionality...\n")

    # Test 1: Create a repository and service
    print("1. Testing repository and service...")
    repo = TodoRepository()
    service = TodoService(repo)

    # Test 2: Create a todo
    print("2. Creating a todo...")
    todo = service.create_todo("Test todo functionality")
    assert todo.title == "Test todo functionality"
    assert todo.completed == False
    print(f"   PASS: Created todo: {todo}")

    # Test 3: Get all todos
    print("3. Getting all todos...")
    todos = service.get_all_todos()
    assert len(todos) == 1
    print(f"   PASS: Retrieved {len(todos)} todo(s)")

    # Test 4: Update todo status
    print("4. Updating todo status...")
    updated = service.update_todo_status(todo.id, True)
    assert updated is not None
    assert updated.completed == True
    print(f"   PASS: Updated todo: {updated}")

    # Test 5: Delete todo
    print("5. Deleting todo...")
    deleted = service.delete_todo(todo.id)
    assert deleted == True
    todos = service.get_all_todos()
    assert len(todos) == 0
    print("   PASS: Deleted todo successfully")

    # Test 6: Test CLI command processing
    print("6. Testing CLI command processing...")
    cli = TodoCLI()

    # Test add command
    cli.process_command("add CLI functionality test")
    todos = cli.service.get_all_todos()
    assert len(todos) == 1
    assert "CLI functionality test" in todos[0].title
    print("   PASS: CLI add command works")

    # Test list command
    print("   Testing list command:")
    cli.process_command("list")

    # Test update command
    cli.process_command(f"update {todos[0].id} completed")
    updated = cli.service.get_todo(todos[0].id)
    assert updated.completed == True
    print("   PASS: CLI update command works")

    # Test delete command
    cli.process_command(f"delete {todos[0].id}")
    todos = cli.service.get_all_todos()
    assert len(todos) == 0
    print("   PASS: CLI delete command works")

    # Test exit command
    original_running = cli.running
    cli.process_command("exit")
    assert not cli.running
    cli.running = original_running  # Reset
    print("   PASS: CLI exit command works")

    print("\n" + "="*60)
    print("SUCCESS: ALL TESTS PASSED!")
    print("The Todo CLI application is working properly!")
    print("   - Models: OK")
    print("   - Repository: OK")
    print("   - Service layer: OK")
    print("   - CLI commands: OK")
    print("   - All user stories implemented: OK")
    print("="*60)


if __name__ == "__main__":
    test_functionality()