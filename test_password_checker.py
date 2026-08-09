import pytest

from main import password_strength

def test_none():
    with pytest.raises(TypeError):
        password_strength(None)

def test_integer():
    with pytest.raises(TypeError):
        password_strength(12345678)

def test_weak():
    assert password_strength("abc") == "Weak"

def test_medium():
    assert password_strength("Password") == "Medium"

def test_strong():
    assert password_strength("Password123!") == "Strong"

def test_numbers_only():
    assert password_strength("12345678") == "Medium"

def test_medium_with_number():
    assert password_strength("Password1") == "Medium"