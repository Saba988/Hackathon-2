# Todo Service Contract

## Overview
This document defines the contract for the Todo Service, which provides the core business logic for the Todo CLI application.

## Service Interface

### create_todo(title: str) -> Todo
**Purpose**: Creates a new todo with the given title
**Parameters**:
- title: string (required) - The title of the new todo
**Returns**: Todo object with assigned ID and default status of pending
**Validation**: Title must not be empty
**Errors**: ValueError if title is empty

### get_all_todos() -> List[Todo]
**Purpose**: Retrieves all todos in the system
**Parameters**: None
**Returns**: List of all Todo objects, empty list if none exist

### get_todo(id: int) -> Optional[Todo]
**Purpose**: Retrieves a specific todo by its ID
**Parameters**:
- id: integer (required) - The unique identifier of the todo
**Returns**: Todo object if found, None if not found

### update_todo_status(id: int, completed: bool) -> Optional[Todo]
**Purpose**: Updates the completion status of a todo
**Parameters**:
- id: integer (required) - The unique identifier of the todo
- completed: boolean (required) - The new completion status
**Returns**: Updated Todo object if successful, None if todo not found
**Errors**: ValueError if id is invalid

### delete_todo(id: int) -> bool
**Purpose**: Deletes a todo by its ID
**Parameters**:
- id: integer (required) - The unique identifier of the todo
**Returns**: True if deletion was successful, False if todo not found

## Data Structures

### Todo
**Properties**:
- id: integer - Unique identifier
- title: string - The todo description
- completed: boolean - Completion status (default: false)

## Error Handling
- All methods should handle invalid inputs gracefully
- Methods that expect to find a todo should return None if not found
- Validation errors should raise appropriate exceptions