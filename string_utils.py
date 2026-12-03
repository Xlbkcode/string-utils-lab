# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом."""
    return s == s[::-1]
