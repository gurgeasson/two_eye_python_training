'''
Instructions
Write a unittest method to test that dividing by zero raises a ZeroDivisionError using assertRaises.
Fix 3 bugs.
Optional: Improve the code using simple best practices.
'''

import unittest

def divide(a, b):
    return a / b

class TestDivide(unittest.TestCase):
    def test_zero_div(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

if __name__ == "__main__":
    unittest.main()
