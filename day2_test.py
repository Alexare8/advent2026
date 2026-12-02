import unittest

from day2 import distance_travelled, maximize_distance


class TestDay1(unittest.TestCase):
    def test_example_1(self):
        program = "obbvb"
        expected = 16
        self.assertEqual(distance_travelled(program), expected)

    def test_example_2(self):
        program = "roygbv"
        expected = 11
        self.assertEqual(distance_travelled(program), expected)

    def test_example_3(self):
        program = "vbgyor"
        expected = 30
        self.assertEqual(distance_travelled(program), expected)

    def test_example_4(self):
        program = "vvvvvv"
        expected = 35
        self.assertEqual(distance_travelled(program), expected)

    def test_example_5(self):
        program = "rybryb"
        expected = 32
        new_program = maximize_distance(program)
        self.assertEqual(distance_travelled(new_program), expected)

    def test_example_6(self):
        program = "vrvbvg"
        expected = 33
        new_program = maximize_distance(program)
        self.assertEqual(distance_travelled(new_program), expected)

    def test_example_7(self):
        program = "groovyyoyo"
        expected = 55
        new_program = maximize_distance(program)
        self.assertEqual(distance_travelled(new_program), expected)

    def test_example_8(self):
        program = "roygbvroygbvroygbv"
        expected = 103
        new_program = maximize_distance(program)
        self.assertEqual(distance_travelled(new_program), expected)


if __name__ == "__main__":
    unittest.main()
