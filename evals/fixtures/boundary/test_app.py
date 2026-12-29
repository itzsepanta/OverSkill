import unittest
from app import subtotal


class HappyPath(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(subtotal(5, 2), 10)
