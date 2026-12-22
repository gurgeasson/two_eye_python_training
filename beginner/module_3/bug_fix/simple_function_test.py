'''
Instructions
Write a unittest class TestAdd with a method test_add that tests add(2, 3) returns 5 using assertEqual.
Fix 2 bugs.
Optional: Improve the code using simple best practices.
'''

import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
