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
        primes = [7919, 104729, 1000003]
        for number in primes:
            with self.subTest(number=number):
                self.assertTrue(is_prime(number))

    def test_large_composite(self):
        composites = [1000000, 999999, 1004]
        for number in composites:
            with self.subTest(number=number):
                self.assertFalse(is_prime(number))

    def test_invalid_boolean(self):
        for value in [True, False]:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    is_prime(value)

    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            is_prime("hello")

    def test_invalid_float(self):
        floats = [5.0, 7.2, 0.0, -3.5]
        for value in floats:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    is_prime(value)

    def test_invalid_none(self):
        with self.assertRaises(TypeError):
            is_prime(None)

    def test_invalid_collections(self):
        collections = [[1, 2, 3], {"a": 1}, (5,), {7}]
        for item in collections:
            with self.subTest(item=item):
                with self.assertRaises(TypeError):
                    is_prime(item)


if __name__ == "__main__":
    unittest.main()