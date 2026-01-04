# Quickstart: Todo CLI App

## Prerequisites
- Python 3.13 or higher
- UV package manager (for dependency management, though no external dependencies required for Phase I)

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Run the application: `python main.py`

## Usage
The Todo CLI App provides a command-driven interface for managing your tasks:

### Available Commands
- `add <title>` - Add a new todo with the specified title
- `list` - Display all todos with their IDs and status
- `update <id> <status>` - Update the status of a todo (completed/pending)
- `delete <id>` - Delete a todo by its ID
- `exit` - Exit the application

### Example Session
```
> add Buy groceries
Todo added: [1] Buy groceries (pending)

> add Clean the house
Todo added: [2] Clean the house (pending)

> list
Todos:
[1] Buy groceries (pending)
[2] Clean the house (pending)

> update 1 completed
Todo updated: [1] Buy groceries (completed)

> list
Todos:
[1] Buy groceries (completed)
[2] Clean the house (pending)

> exit
Goodbye!
```

## Architecture Overview
- **Models**: Contains the Todo data model
- **Repositories**: In-memory storage for todos
- **Services**: Business logic for todo operations
- **CLI**: Command-line interface for user interaction
- **Utils**: Utility functions for validation and helpers