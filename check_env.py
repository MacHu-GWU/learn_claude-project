#!/usr/bin/env python3
"""
Script to display all environment variables and HOME path
Useful for identifying Claude Code web runtime environment
"""

import os
import sys

def main():
    print("=" * 80)
    print("ENVIRONMENT VARIABLES")
    print("=" * 80)
    print()

    # Get all environment variables and sort them
    env_vars = sorted(os.environ.items())

    for key, value in env_vars:
        print(f"{key}={value}")

    print()
    print("=" * 80)
    print("HOME DIRECTORY INFORMATION")
    print("=" * 80)
    print()

    home_path = os.environ.get('HOME', 'HOME not set')
    print(f"$HOME absolute path: {home_path}")
    print(f"os.path.expanduser('~'): {os.path.expanduser('~')}")

    # Check if HOME directory exists
    if home_path != 'HOME not set':
        print(f"HOME directory exists: {os.path.isdir(home_path)}")

    print()
    print("=" * 80)
    print("ADDITIONAL RUNTIME INFORMATION")
    print("=" * 80)
    print()
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    print(f"Current working directory: {os.getcwd()}")
    print(f"User: {os.environ.get('USER', 'Not set')}")
    print()

if __name__ == "__main__":
    main()
