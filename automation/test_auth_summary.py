import unittest
from auth_summary import summarize


class SummaryTests(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(summarize(['{"outcome":"failure"}', '{"outcome":"success"}', 'bad', '[]']), dict(valid=2, failure=1, success=1, invalid=2))

    def test_empty(self):
        self.assertEqual(summarize([]), dict(valid=0, failure=0, success=0, invalid=0))


if __name__ == '__main__':
    unittest.main()
