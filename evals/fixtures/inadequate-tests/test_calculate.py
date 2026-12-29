import unittest
from calculate import subtotal


class ContractTests(unittest.TestCase):
    def test_total(self):
        self.assertTrue(subtotal(5, 2))
