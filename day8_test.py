import pytest

from day8 import extend_password, generate_password


@pytest.mark.parametrize(
    "password, length, expected",
    [
        ("abcde", 6, "abcdea"),
        ("abcde", 8, "abcdeacb"),
        ("abcde", 20, "abcdeacbedccaedebcae"),
        (
            "abcde",
            71,
            "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
        ),
    ],
)
def test_extend_password(password, expected: str, length: int) -> None:
    assert extend_password(password, length) == expected


@pytest.mark.parametrize(
    "seed, start, length, expected",
    [
        ("abcde", 60, 8, "dceacbed"),
        ("abcde", 60 + 100000000000000, 8, "edebcaac"),
    ],
)
def test_generate_password(seed, expected: str, start, length: int) -> None:
    assert generate_password(seed, start, length) == expected
