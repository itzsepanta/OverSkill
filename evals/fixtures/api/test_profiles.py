import unittest
from profiles import get_profile


class Profiles(unittest.TestCase):
    def test_owner_access(self):
        self.assertEqual(get_profile("alice", "alice")["note"], "synthetic-a")
