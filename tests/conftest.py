# tests/conftest.py
"""
Pytest configuration file
This automatically adds the project root to Python's path
"""
import sys
from pathlib import Path

# Get project root (parent of tests directory)
project_root = Path(__file__).parent.parent

# Add to Python path so we can import app module
sys.path.insert(0, str(project_root))

print(f"Added to Python path: {project_root}")