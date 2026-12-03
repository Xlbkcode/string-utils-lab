# string_utils.py
def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом без урахування пробілів і розділових знаків."""
    cleaned = "".join(ch for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    samples = [
        "радар",
        "а роза упала на лапу азора!",
        "кіт утік",
        "привіт",
    ]
    for item in samples:
        print(f"{item!r} -> {is_palindrome(item)}")
