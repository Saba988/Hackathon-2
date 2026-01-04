"""
Todo CLI
Menu-driven interface for the todo application.
"""
from typing import Optional
from ..services.todo_service import TodoService
from ..repositories.todo_repository import TodoRepository
from ..models.todo import Todo


class TodoCLI:
    """Menu-driven interface for the todo application."""

    def __init__(self):
        """Initialize the CLI with necessary services."""
        self.repository = TodoRepository()
        self.service = TodoService(self.repository)
        self.running = True

    def run(self):
        """Run the main CLI loop with menu options."""
        print("Welcome to the Todo CLI App!")
        print("Choose an option by entering the corresponding number:")

        while self.running:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (1-6): ").strip()

                if choice == "1":
                    self.handle_add_todo()
                elif choice == "2":
                    self.handle_list_todos()
                elif choice == "3":
                    self.handle_update_todo()
                elif choice == "4":
                    self.handle_delete_todo()
                elif choice == "5":
                    self.handle_view_todo()
                elif choice == "6":
                    self.exit_app()
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("TODO APPLICATION - MAIN MENU")
        print("="*40)
        print("1. Add a new todo")
        print("2. List all todos")
        print("3. Update todo status")
        print("4. Delete a todo")
        print("5. View a specific todo")
        print("6. Exit application")
        print("="*40)

    def handle_add_todo(self):
        """Handle adding a new todo."""
        print("\n--- ADD TODO ---")
        title = input("Enter the todo title: ").strip()
        if not title:
            print("Error: Todo title cannot be empty.")
            return

        try:
            todo = self.service.create_todo(title)
            print(f"✓ Todo added: {todo}")
        except ValueError as e:
            print(f"✗ Error: {e}")

    def handle_list_todos(self):
        """Handle listing all todos."""
        print("\n--- ALL TODOS ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos found.")
        else:
            print(f"Found {len(todos)} todo(s):")
            for todo in todos:
                status_icon = "✓" if todo.completed else "○"
                print(f"  {status_icon} {todo}")

    def handle_update_todo(self):
        """Handle updating a todo's status."""
        print("\n--- UPDATE TODO STATUS ---")
        try:
            todo_id = int(input("Enter the todo ID to update: "))
        except ValueError:
            print("Error: Please enter a valid number for the ID.")
            return

        # Check if todo exists
        todo = self.service.get_todo(todo_id)
        if not todo:
            print(f"Todo with ID {todo_id} not found.")
            return

        print(f"Current todo: {todo}")
        print("Select new status:")
        print("1. Pending")
        print("2. Completed")

        status_choice = input("Enter your choice (1-2): ").strip()

        if status_choice == "1":
            new_status = False
            status_name = "pending"
        elif status_choice == "2":
            new_status = True
            status_name = "completed"
        else:
            print("Invalid choice. Todo status not changed.")
            return

        updated_todo = self.service.update_todo_status(todo_id, new_status)
        if updated_todo:
            print(f"✓ Todo updated: {updated_todo}")
        else:
            print(f"✗ Failed to update todo with ID {todo_id}.")

    def handle_delete_todo(self):
        """Handle deleting a todo."""
        print("\n--- DELETE TODO ---")
        try:
            todo_id = int(input("Enter the todo ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid number for the ID.")
            return

        # Check if todo exists before deletion
        todo = self.service.get_todo(todo_id)
        if not todo:
            print(f"Todo with ID {todo_id} not found.")
            return

        print(f"About to delete: {todo}")
        confirm = input("Are you sure? (y/N): ").strip().lower()

        if confirm in ['y', 'yes']:
            success = self.service.delete_todo(todo_id)
            if success:
                print(f"✓ Todo with ID {todo_id} deleted successfully.")
            else:
                print(f"✗ Failed to delete todo with ID {todo_id}.")
        else:
            print("Deletion cancelled.")

    def handle_view_todo(self):
        """Handle viewing a specific todo."""
        print("\n--- VIEW TODO ---")
        try:
            todo_id = int(input("Enter the todo ID to view: "))
        except ValueError:
            print("Error: Please enter a valid number for the ID.")
            return

        todo = self.service.get_todo(todo_id)
        if todo:
            status_text = "Completed" if todo.completed else "Pending"
            print(f"Todo Details:")
            print(f"  ID: {todo.id}")
            print(f"  Title: {todo.title}")
            print(f"  Status: {status_text}")
        else:
            print(f"Todo with ID {todo_id} not found.")

    def exit_app(self):
        """Exit the application."""
        print("\nThank you for using the Todo CLI App!")
        print("Goodbye!")
        self.running = False