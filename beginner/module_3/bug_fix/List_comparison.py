'''
Instructions
Write a unittest method to check it returns [1, 3, 5] using assertEqual.
Fix 2 bugs.
Optional: Improve the code using simple best practices.
'''

import unittest

def get_odds():
    return [1, 3, 5]

class TestOdds(unittest.TestCase):
    def test_odds(self):
        self.assertEqual(get_odds(), [1, 3, 5])

if __name__ == "__main__":
    unittest.main()
