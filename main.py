import string

def is_strong_password(text):
    has_upper = any(char.isupper() for char in text)
    has_lower = any(char.islower() for char in text)
    has_special = any(char in string.punctuation for char in text)
    has_number = any(char.isdigit() for char in text)
    return has_upper and has_lower and has_special and has_number

def password_strength(password):
    if len(password) < 8:
        return "Weak"
    elif is_strong_password(password):
        return "Strong"
    else:
        return "Medium"

def main():
    password = input("Enter the password: ")
    print(password_strength(password))

if __name__ == "__main__":
    main()