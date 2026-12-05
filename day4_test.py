import pytest

from day4 import fit_instruction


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
    assert fit_instruction(partial_barcode) == expected
