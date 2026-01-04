#!/usr/bin/env python3
"""
Todo CLI Application
A simple in-memory menu-driven command-line todo application with numbered options.
"""

from src.cli.todo_cli import TodoCLI


def main():
    """Main entry point for the menu-driven Todo CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
    