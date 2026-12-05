import pytest

from day4 import check_instructions, fix_barcode


@pytest.mark.parametrize(
    "partial_barcode, instruction, expected",
    [
        ("rgbrgbrgbr", "rgb", 3),
        ("?rv", "vrv", 2),
        ("o??v???y", "ovyvo", 5),
        ("??bg?v??", "bvbg", 4),
        ("??b?????", "b", 1),
        ("???", "r", 1),
        ("y???", "y", 1),
        ("????", "r", 1),
        ("r??b?rg?", "rrgb", 4),
    ],
)
def test_fix_barcode(partial_barcode: str, instruction: str, expected: int) -> None:
    assert fix_barcode(partial_barcode) == expected
    assert check_instructions(partial_barcode, instruction) == True
