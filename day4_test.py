import unittest

from day4 import check_instructions, fix_barcode


class TestDay4_FixBarcode(unittest.TestCase):
    def test_example_1(self):
        partial_barcode = "rgbrgbrgbr"
        self.assertEqual(fix_barcode(partial_barcode), 3)

    def test_example_2(self):
        partial_barcode = "?rv"
        self.assertEqual(fix_barcode(partial_barcode), 2)

    def test_example_3(self):
        partial_barcode = "o??v???y"
        self.assertEqual(fix_barcode(partial_barcode), 5)

    def test_example_4(self):
        partial_barcode = "??bg?v??"
        self.assertEqual(fix_barcode(partial_barcode), 4)

    def test_example_5(self):
        partial_barcode = "??b?????"
        self.assertEqual(fix_barcode(partial_barcode), 1)

    def test_example_6(self):
        partial_barcode = "???"
        self.assertEqual(fix_barcode(partial_barcode), 1)

    def test_example_7(self):
        partial_barcode = "y???"
        self.assertEqual(fix_barcode(partial_barcode), 1)

    def test_example_8(self):
        partial_barcode = "????"
        self.assertEqual(fix_barcode(partial_barcode), 1)

    def test_example_9(self):
        partial_barcode = "r??b?rg?"
        self.assertEqual(fix_barcode(partial_barcode), 4)

    def test_exmaple_combo(self):
        barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
        instructions = 0
        for partial_code in barcodes:
            instructions += fix_barcode(partial_code)
        self.assertEqual(instructions, 16)


class TestDay4_CheckInstructions(unittest.TestCase):
    def test_example_1(self):
        partial_barcode = "rgbrgbrgbr"
        instructions = "rgb"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_2(self):
        partial_barcode = "?rv"
        instructions = "vrv"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_3(self):
        partial_barcode = "o??v???y"
        instructions = "ovyvo"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_4(self):
        partial_barcode = "??bg?v??"
        instructions = "bvbg"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_5(self):
        partial_barcode = "??b?????"
        instructions = "b"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_6(self):
        partial_barcode = "???"
        instructions = "r"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_7(self):
        partial_barcode = "??bg?v??"
        instructions = "r"
        self.assertEqual(check_instructions(partial_barcode, instructions), False)

    def test_example_8(self):
        partial_barcode = "r??b?rg?"
        instructions = "rrgb"
        self.assertEqual(check_instructions(partial_barcode, instructions), True)

    def test_example_9(self):
        partial_barcode = "r??b?rg?"
        instructions = "rgb"
        self.assertEqual(check_instructions(partial_barcode, instructions), False)


if __name__ == "__main__":
    unittest.main()
