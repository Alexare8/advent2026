import unittest
from collections import Counter

from day1 import least_common, most_common


class TestDay1(unittest.TestCase):
    def test_most_common_example(self):
        id_list = [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76,
        ]
        expected = 186276
        self.assertEqual(most_common(Counter(id_list)), expected)

    def test_least_common_example(self):
        id_list = [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76,
        ]
        expected = 193050
        self.assertEqual(least_common(Counter(id_list)), expected)


if __name__ == "__main__":
    unittest.main()
