# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом без урахування пробілів і розділових знаків."""
    cleaned = "".join(ch for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
