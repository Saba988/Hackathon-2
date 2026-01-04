# Data Model: Todo CLI App

## Todo Entity

**Attributes:**
- `id`: Integer - Unique identifier for the todo item (auto-generated)
- `title`: String - The text description of the todo item (required, non-empty)
- `completed`: Boolean - Status indicating whether the todo is completed (default: False)

**Validation Rules:**
- `id` must be a positive integer
- `title` must be a non-empty string (length > 0)
- `completed` must be a boolean value

**State Transitions:**
- `pending` → `completed`: When user marks todo as completed
- `completed` → `pending`: When user marks todo as not completed

## Todo Repository Interface

**Methods:**
- `add(todo: Todo) -> Todo`: Add a new todo to the repository and return it with assigned ID
- `get_all() -> List[Todo]`: Retrieve all todos from the repository
- `get_by_id(id: int) -> Optional[Todo]`: Retrieve a specific todo by its ID
- `update(todo: Todo) -> Optional[Todo]`: Update an existing todo in the repository
- `delete(id: int) -> bool`: Delete a todo by its ID, return True if successful

**Constraints:**
- Repository maintains in-memory storage only
- Repository does not persist data beyond application lifetime
- Repository ensures ID uniqueness

## Todo Service Interface

**Methods:**
- `create_todo(title: str) -> Todo`: Create a new todo with the given title
- `get_all_todos() -> List[Todo]`: Get all todos
- `get_todo(id: int) -> Optional[Todo]`: Get a specific todo by ID
- `update_todo_status(id: int, completed: bool) -> Optional[Todo]`: Update the status of a todo
- `delete_todo(id: int) -> bool`: Delete a todo by ID
- `validate_todo_title(title: str) -> bool`: Validate that the title is acceptable

**Business Rules:**
- Todo titles must not be empty
- Only existing todos can be updated or deleted
- Service handles validation before repository operations