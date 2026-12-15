import unittest
from check_updates import needs_update

class TestNeedsUpdate(unittest.TestCase):
    def test_old_machine(self):
        self.assertTrue(needs_update(45))

    def test_recent_machine(self):
        self.assertFalse(needs_update(3))
