"""in this code we will write a test for the index function in code.py file"""
from .code import index

def test_index():
    """this function will test the index function."""
    response = index()
    assert response == {"message": "Hello, World!"}
