import unittest

from booking import cancel


class CancellationTests(unittest.TestCase):
    def test_draft_can_be_cancelled(self):
        self.assertEqual(cancel("draft"), "cancelled")


if __name__ == "__main__":
    unittest.main()
