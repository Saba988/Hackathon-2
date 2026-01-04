# Research: Todo CLI App

## Decision: Python Version and Dependencies
**Rationale**: Using Python 3.13+ as specified in the requirements with only standard library dependencies to comply with Phase I constraints of no external dependencies.

**Alternatives considered**:
- Using external libraries like Pydantic for data validation (rejected to maintain simplicity and comply with no-external-dependencies constraint)
- Using older Python versions (rejected to maintain consistency with requirements)

## Decision: In-Memory Storage Implementation
**Rationale**: Using a simple list-based in-memory store with a global variable to hold todos, as required by Phase I constraints (no files, no DB).

**Alternatives considered**:
- Using dictionaries for faster lookups (rejected initially, may be reconsidered if performance issues arise)
- Using a class-based approach to encapsulate the in-memory store (selected for better organization)

## Decision: CLI Architecture Pattern
**Rationale**: Using a command pattern with a main loop that parses user input and routes to appropriate handlers. This provides a clean separation between input handling and business logic.

**Alternatives considered**:
- Using argparse library (rejected as overkill for simple command parsing)
- Direct sys.argv parsing (selected for simplicity and control)

## Decision: Unique ID Generation
**Rationale**: Using a simple auto-incrementing integer ID system with a global counter to ensure uniqueness within the session.

**Alternatives considered**:
- Using UUIDs (rejected for simplicity - auto-incrementing integers sufficient for this use case)
- Using timestamps (rejected as they don't guarantee uniqueness in rapid operations)