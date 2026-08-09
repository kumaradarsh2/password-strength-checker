# Password Strength Checker

A simple command-line Python program that checks the strength of a password.

## Features

- Checks password length
- Checks for uppercase and lowercase letters
- Checks for numbers
- Checks for special characters
- Classifies passwords as:
  - Weak
  - Medium
  - Strong
- Includes unit tests using `pytest`
- Tests invalid input types using `pytest.raises()`

## How It Works

A password is considered:

- **Weak** if it has fewer than 8 characters.
- **Strong** if it has at least 8 characters and contains:
  - An uppercase letter
  - A lowercase letter
  - A number
  - A special character
- **Medium** if it is at least 8 characters but does not meet all the requirements for a strong password.

## Requirements

- Python 3
- pytest

Install pytest with:

```bash
pip install pytest