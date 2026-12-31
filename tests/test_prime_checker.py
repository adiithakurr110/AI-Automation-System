import unittest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from prime_checker import is_prime


class TestPrimeChecker(unittest.TestCase):

    def test_prime_numbers(self):
        for number in [2, 3, 5, 7, 11, 17, 19, 23]:
            with self.subTest(number=number):
                self.assertTrue(is_prime(number))

    def test_non_prime_numbers(self):
        for number in [-7, 0, 1, 4, 6, 8, 9, 10, 20, 25]:
            with self.subTest(number=number):
                self.assertFalse(is_prime(number))

    def test_large_prime(self):
        self.assertTrue(is_prime(7919))

    def test_invalid_boolean(self):
        with self.assertRaises(TypeError):
            is_prime(True)

    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            is_prime("hello")


if __name__ == "__main__":
    unittest.main()