import unittest
from math import sqrt

def add(a, b):
    return a + b

class TestMathFunctions(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(3, 4), 7)

    def test_sqrt(self):
        self.assertEqual(sqrt(16), 4)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            sqrt(-1)

if __name__ == "__main__":
    unittest.main()
