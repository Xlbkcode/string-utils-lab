# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом без урахування регістру."""
    cleaned = s.lower()
    return cleaned == cleaned[::-1]
