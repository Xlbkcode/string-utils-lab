# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом без урахування регістру, пробілів і розділових знаків."""
    if not isinstance(s, str):
        raise TypeError("Очікується рядок")
    cleaned = "".join(ch for ch in s.casefold() if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    samples = [
        "Радар",
        "А роза упала на лапу Азора!",
        "Madam, I'm Adam",
        "Кіт утік",
        "Привіт",
    ]
    for item in samples:
        print(f"{item!r} -> {is_palindrome(item)}")
