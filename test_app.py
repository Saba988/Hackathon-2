#!/usr/bin/env python3
"""
Test script to verify the Todo CLI application functionality.
"""
import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from models.todo import Todo
from repositories.todo_repository import TodoRepository
from services.todo_service import TodoService
from cli.todo_cli import TodoCLI


def test_models():
    """Test the Todo model."""
    print("Testing Todo model...")
    todo = Todo(id=1, title="Test todo", completed=False)
    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed == False
    print("✓ Todo model works")

    # Test string representation
    assert str(todo) == "[1] Test todo (pending)"
    todo.completed = True
    assert str(todo) == "[1] Test todo (completed)"
    print("✓ Todo string representation works")


def test_repository():
    """Test the TodoRepository."""
    print("\nTesting TodoRepository...")
    repo = TodoRepository()

    # Test adding a todo
    todo = Todo(id=1, title="Test todo", completed=False)
    added = repo.add(todo)
    assert added.id == 1
    assert len(repo.get_all()) == 1
    print("✓ Repository add/get works")

    # Test updating a todo
    todo.completed = True
    updated = repo.update(todo)
    assert updated is not None
    assert updated.completed == True
    print("✓ Repository update works")

    # Test deleting a todo
    deleted = repo.delete(1)
    assert deleted == True
    assert len(repo.get_all()) == 0
    print("✓ Repository delete works")


def test_service():
    """Test the TodoService."""
    print("\nTesting TodoService...")
    repo = TodoRepository()
    service = TodoService(repo)

    # Test creating a todo
    todo = service.create_todo("Service test todo")
    assert todo.title == "Service test todo"
    assert todo.completed == False
    print("✓ Service create works")

    # Test getting all todos
    todos = service.get_all_todos()
    assert len(todos) == 1
    print("✓ Service get all works")

    # Test updating status
    updated = service.update_todo_status(todo.id, True)
    assert updated is not None
    assert updated.completed == True
    print("✓ Service update status works")

    # Test deleting
    deleted = service.delete_todo(todo.id)
    assert deleted == True
    print("✓ Service delete works")


def test_cli():
    """Test the CLI command processing."""
    print("\nTesting CLI command processing...")
    cli = TodoCLI()

    # Test add command
    cli.process_command("add CLI test todo")
    todos = cli.service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "CLI test todo"
    print("✓ CLI add command works")

    # Test list command (this will print output)
    print("  List command output:")
    cli.process_command("list")

    # Test update command
    cli.process_command(f"update {todos[0].id} completed")
    updated = cli.service.get_todo(todos[0].id)
    assert updated.completed == True
    print("✓ CLI update command works")

    # Test delete command
    cli.process_command(f"delete {todos[0].id}")
    todos = cli.service.get_all_todos()
    assert len(todos) == 0
    print("✓ CLI delete command works")

    # Test exit command
    original_running = cli.running
    cli.process_command("exit")
    assert cli.running == False
    cli.running = original_running  # Reset for further testing
    print("✓ CLI exit command works")


def main():
    """Run all tests."""
    print("Testing Todo CLI Application...\n")

    try:
        test_models()
        test_repository()
        test_service()
        test_cli()

        print("\n" + "="*50)
        print("🎉 ALL TESTS PASSED!")
        print("The Todo CLI application is working properly!")
        print("="*50)

    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

    return True


if __name__ == "__main__":
    success = main()
    if success:
        print("\n✅ Application validation successful!")
    else:
        print("\n❌ Application validation failed!")
        sys.exit(1)