'''
Instructions:
Write a unittest method to test is_even(4) using assertTrue.
Fix 2 bugs.
Optional: Improve the code using simple best practices.
'''

import unittest

def is_even(n):
    return n % 2 == 0

class TestIsEven(unittest.TestCase):
    def test_even(self):
        self.assertTrue(is_even(4))
    
    def test_odd(self):
        self.assertFalse(is_even(3))

if __name__ == "__main__":
    unittest.main()
