import re

def is_valid_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

def is_strong_password(password: str) -> bool:
    if len(password) < 8: return False
    if not any(c.isupper() for c in password): return False
    if not any(c.islower() for c in password): return False
    if not any(c.isdigit() for c in password): return False
    if not any(c in "!@#$%^&*()_+" for c in password): return False
    return True

def extract_numbers(text: str) -> list:
    return [int(num) for num in re.findall(r"\d+", text)]

def reverse_string(text: str) -> str:
    return text[::-1]

def count_special_chars(text: str) -> int:
    return len(re.findall(r"[^a-zA-Z0-9\s]", text))

def remove_duplicate_words(text: str) -> str:
    words = text.split()
    return " ".join(sorted(set(words), key=words.index))
