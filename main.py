#!/usr/bin/env python3
"""
Project Capabilities Demo
=========================

This project can help you with:

1. **File Operations**: Read, write, and manage files
2. **Data Processing**: Parse and transform data
3. **Automation**: Automate repetitive tasks
4. **API Integration**: Connect to external services
5. **Data Analysis**: Process and analyze datasets

Usage Examples:
    python main.py --help              # Show help
    python main.py greet <name>        # Personalized greeting
    python main.py calc <expression>   # Simple calculator
    python main.py file <path>         # File info
"""

import argparse
import os
import sys
from pathlib import Path


def greet(name: str) -> str:
    """Generate a personalized greeting."""
    return f"Hello, {name}! Welcome to the project."


def calculate(expression: str) -> float:
    """Safely evaluate a simple mathematical expression."""
    allowed_chars = set("0123456789+-*/(). ")
    if not all(c in allowed_chars for c in expression):
        raise ValueError("Invalid characters in expression")
    try:
        return eval(expression)
    except Exception as e:
        raise ValueError(f"Invalid expression: {e}")


def get_file_info(filepath: str) -> dict:
    """Get information about a file."""
    path = Path(filepath)
    if not path.exists():
        return {"error": f"File not found: {filepath}"}
    
    stats = path.stat()
    return {
        "name": path.name,
        "size_bytes": stats.st_size,
        "modified": stats.st_mtime,
        "is_file": path.is_file(),
        "is_dir": path.is_dir(),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Project capabilities demonstration"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Greet command
    greet_parser = subparsers.add_parser("greet", help="Show a greeting")
    greet_parser.add_argument("name", help="Your name")
    
    # Calculator command
    calc_parser = subparsers.add_parser("calc", help="Calculate expression")
    calc_parser.add_argument("expression", help="Math expression (e.g., '2 + 2')")
    
    # File info command
    file_parser = subparsers.add_parser("file", help="Get file information")
    file_parser.add_argument("path", help="Path to file")
    
    args = parser.parse_args()
    
    if args.command == "greet":
        print(greet(args.name))
    elif args.command == "calc":
        try:
            result = calculate(args.expression)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.command == "file":
        info = get_file_info(args.path)
        if "error" in info:
            print(f"Error: {info['error']}", file=sys.stderr)
            sys.exit(1)
        else:
            for key, value in info.items():
                print(f"{key}: {value}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
