import pytest

from day5 import (
    append,
    backspace,
    divide,
    four_digits,
    multiply,
    octal,
    register_operations,
    substitute,
    three_presses,
)


@pytest.mark.parametrize(
    "button_num, display_num, expected",
    [
        (3, 0, 3),
        (3, 3, 33),
        (4, 5, 54),
        (0, 0, 0),
        (7, 134, 1347),
        (11, 6, 611),
    ],
)
def test_append(button_num, display_num, expected: int) -> None:
    append_button = append(button_num)
    assert append_button(display_num) == expected


@pytest.mark.parametrize(
    "button_num, display_num, expected",
    [
        (11, 0, 0),
        (11, 123, 1353),
        (0, 5, 0),
        (0, 0, 0),
        (7, 1, 7),
    ],
)
def test_multiply(button_num, display_num, expected: int) -> None:
    multiply_button = multiply(button_num)
    assert multiply_button(display_num) == expected


@pytest.mark.parametrize(
    "button_num, display_num, expected",
    [
        (7, 118, 16),
        (7, 16, 2),
        (7, 2, 0),
        (10, 0, 0),
        (4, 134, 33),
        (2, 6, 3),
    ],
)
def test_divide(button_num, display_num, expected: int) -> None:
    divide_button = divide(button_num)
    assert divide_button(display_num) == expected


@pytest.mark.parametrize(
    "old_digit, new_digit, display_num, expected",
    [
        ("0", "8", 0, 8),
        ("1", "8", 101, 808),
        ("1", "9", 1234, 9234),
    ],
)
def test_substitute(old_digit, new_digit: str, display_num, expected: int) -> None:
    sub_button = substitute(old_digit, new_digit)
    assert sub_button(display_num) == expected


@pytest.mark.parametrize(
    "display_num, expected",
    [
        (0, 0),
        (1, 1),
        (8, 10),
        (64, 100),
        (123, 173),
        (173, 255),
    ],
)
def test_octal(display_num, expected: int) -> None:
    assert octal(display_num) == expected


@pytest.mark.parametrize(
    "display_num, expected",
    [
        (12345, 1234),
        (54, 5),
        (26, 2),
        (2, 0),
        (0, 0),
    ],
)
def test_backspace(display_num, expected: int) -> None:
    assert backspace(display_num) == expected


def test_three_presses() -> None:
    raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]\n"
    operations = register_operations(list(raw_buttons.split()))
    assert three_presses(operations) == 4268


def test_four_digits() -> None:
    raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]\n"
    operations = register_operations(list(raw_buttons.split()))
    assert four_digits(operations) == 35332647
