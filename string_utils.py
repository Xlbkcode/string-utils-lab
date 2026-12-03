# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом без урахування регістру."""
    if not isinstance(s, str):
        raise TypeError("Очікується рядок")
    cleaned = s.casefold()
    return cleaned == cleaned[::-1]
