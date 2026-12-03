import unittest
from string_utils import is_palindrome


class PalindromeTests(unittest.TestCase):
    def test_simple_ignore_case(self):
        self.assertTrue(is_palindrome("Радар"))

    def test_phrase_with_punctuation(self):
        self.assertTrue(is_palindrome("А роза упала на лапу Азора!"))
        self.assertTrue(is_palindrome("Madam, I'm Adam"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("Привіт"))

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            is_palindrome(12345)


if __name__ == "__main__":
    unittest.main(verbosity=2)
