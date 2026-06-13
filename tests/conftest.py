import pytest
from src.grades import Student, Gradebook

@pytest.fixture
def student():
    return Student("Alex", "1")

@pytest.fixture
def gradebook():
    return Gradebook()