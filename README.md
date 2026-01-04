# Todo CLI App

A simple in-memory menu-driven command-line todo application built with Python and managed with UV.

## Features

- Add new todos
- List all todos
- Update todo status (completed/pending)
- Delete todos
- Clean exit functionality
- Menu-driven interface for intuitive navigation

## Requirements

- Python 3.13 or higher
- UV package manager

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:

```bash
uv sync
```

4. Run the application:

```bash
uv run python main.py
# or
python main.py
```

## Usage

The application provides a menu-driven command-line interface with numbered options:

1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application

### Example Session

```
Welcome to the Todo CLI App!
Choose an option by entering the corresponding number:

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 1

--- ADD TODO ---
Enter the todo title: Buy groceries
✓ Todo added: [1] Buy groceries (pending)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 1

--- ADD TODO ---
Enter the todo title: Clean the house
✓ Todo added: [2] Clean the house (pending)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 2

--- ALL TODOS ---
Found 2 todo(s):
  ○ [1] Buy groceries (pending)
  ○ [2] Clean the house (pending)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 3

--- UPDATE TODO STATUS ---
Enter the todo ID to update: 1
Current todo: [1] Buy groceries (pending)
Select new status:
1. Pending
2. Completed
Enter your choice (1-2): 2
✓ Todo updated: [1] Buy groceries (completed)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 2

--- ALL TODOS ---
Found 2 todo(s):
  ✓ [1] Buy groceries (completed)
  ○ [2] Clean the house (pending)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 4

--- DELETE TODO ---
Enter the todo ID to delete: 2
About to delete: [2] Clean the house (pending)
Are you sure? (y/N): y
✓ Todo with ID 2 deleted successfully.

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 2

--- ALL TODOS ---
Found 1 todo(s):
  ✓ [1] Buy groceries (completed)

========================================
TODO APPLICATION - MAIN MENU
========================================
1. Add a new todo
2. List all todos
3. Update todo status
4. Delete a todo
5. View a specific todo
6. Exit application
========================================

Enter your choice (1-6): 6

Thank you for using the Todo CLI App!
Goodbye!
```

## Architecture

The application follows clean architecture principles with separation of concerns:

- **Models**: Contains the Todo data model
- **Repositories**: In-memory storage for todos
- **Services**: Business logic for todo operations
- **CLI**: Menu-driven command-line interface for user interaction
- **Utils**: Utility functions for validation and helpers

## Development

This project uses UV for package management. To set up the development environment:

```bash
# Install dependencies
uv sync

# Run tests
uv run python -m unittest discover -s tests

# Run the application
uv run python main.py
```