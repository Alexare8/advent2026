import unittest

from day3 import advanced_count_squares, count_squares


class TestDay3(unittest.TestCase):
    def test_example_1(self):
        input = """#...#
        .....
        .....
        .....
        #...#"""
        self.assertEqual(count_squares(input), 1)

    def test_example_2(self):
        input = """.#..#
        .....
        .....
        .#..#
        ....."""
        self.assertEqual(count_squares(input), 1)

    def test_example_3(self):
        input = """.....
        .....
        .##..
        .##..
        ....."""
        self.assertEqual(count_squares(input), 1)

    def test_example_4(self):
        input = """#.###
        .##.#
        ##.##
        .#.#.
        .##.#"""
        self.assertEqual(count_squares(input), 1)

    def test_example_5(self):
        input = """#..#
        .##.
        .##.
        #..#"""
        self.assertEqual(count_squares(input), 2)

    def test_example_6(self):
        input = """#...#
        .....
        ..#.#
        .....
        #.#.#"""
        self.assertEqual(count_squares(input), 2)

    def test_example_7(self):
        input = """#...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#"""
        self.assertEqual(count_squares(input), 2)

    def test_example_8(self):
        input = """.##..
        .##.#
        .....
        #.##.
        ..##."""
        self.assertEqual(count_squares(input), 2)

    def test_example_9(self):
        input = """#.#.#
        .....
        #.#.#
        .....
        #.#.#"""
        self.assertEqual(count_squares(input), 5)

    def test_example_10(self):
        input = """#####
        #####
        #####
        #####
        #####"""
        self.assertEqual(count_squares(input), 30)


class TestDay3Part2(unittest.TestCase):
    def test_example_1(self):
        input = """#...#
        .....
        .....
        .....
        #...#"""
        self.assertEqual(advanced_count_squares(input), 1)

    def test_example_2(self):
        input = """.#...
        ....#
        .....
        #....
        ...#."""
        self.assertEqual(advanced_count_squares(input), 1)

    def test_example_3(self):
        input = """..#..
        .....
        #...#
        .....
        ..#.."""
        self.assertEqual(advanced_count_squares(input), 1)

    def test_example_4(self):
        input = """....#..
        .......
        #......
        .......
        ......#
        .......
        ..#...."""
        self.assertEqual(advanced_count_squares(input), 1)

    def test_example_5(self):
        input = """#..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#"""
        self.assertEqual(advanced_count_squares(input), 6)

    def test_example_6(self):
        input = """..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#.."""
        self.assertEqual(advanced_count_squares(input), 6)

    def test_example_7(self):
        input = """#.###
        .##.#
        ##.##
        .#.#.
        .##.#"""
        self.assertEqual(advanced_count_squares(input), 5)

    def test_example_8(self):
        input = """#######
        #######
        #######
        #######
        #######
        #######
        #######"""
        self.assertEqual(advanced_count_squares(input), 196)


if __name__ == "__main__":
    unittest.main()
