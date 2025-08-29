"""
Basic tests for RiboDes_custom
"""

import pytest
import os
import sys

# Add the parent directory to the path so we can import the main module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_imports():
    """Test that we can import the main modules."""
    try:
        import Main_BjornRiboDesign
        import ribodesigner
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import modules: {e}")


def test_file_structure():
    """Test that required files exist."""
    required_files = [
        "Main_BjornRiboDesign.py",
        "ribodesigner.py",
        "requirements.txt",
        "README.md",
        "LICENSE",
        ".gitignore"
    ]
    
    for file in required_files:
        assert os.path.exists(file), f"Required file {file} not found"


def test_requirements_format():
    """Test that requirements.txt has proper format."""
    with open("requirements.txt", "r") as f:
        lines = f.readlines()
    
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            # Check if line contains package name and version
            assert ">=" in line or "==" in line, f"Invalid requirement format: {line}"


if __name__ == "__main__":
    pytest.main([__file__]) 