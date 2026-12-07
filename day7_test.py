import pytest

from day7 import Coord, between_path, parse_coord, relative_path, resolve_path


def build_dictionary(raw_instructions):
    instructions = [instruction.split(" is ") for instruction in raw_instructions]
    return {target: path.strip() for target, path in instructions}


raw_instructions = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "G is +0,-0 from H",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and B",
    "X is at 10,10",
    "Y is at 2,2",
    "Z is at 0,0",
]

# instruction_dict = {
#     "A": "at 10606,13707",
#     "B": "+17,-161 from A",
#     "C": "-91,+60 from D",
#     "E": "at 10379,13888",
#     "G": "+0,-0 from H",
#     "SHOVEL": "between F and C",
#     "F": "at 9960,13817",
#     "D": "between E and B",
#     "X": "at 10,10",
#     "Y": "at 2,2",
#     "Z": "at 0,0",
# }


@pytest.mark.parametrize(
    "coord_text, expected",
    [
        ("123,456", (123, 456)),
        ("-2,+8", (-2, 8)),
        ("9960,13817", (9960, 13817)),
        ("0,0", (0, 0)),
    ],
)
def test_parse_coord(coord_text: str, expected: Coord) -> None:
    assert parse_coord(coord_text) == expected


@pytest.mark.parametrize(
    "path, expected",
    [
        ("between F and C", (10185, 13797)),
        ("between E and B", (10501, 13717)),
        ("between X and Z", (5, 5)),
        ("between Y and X", (6, 6)),
    ],
)
def test_between_path(path: str, expected: Coord) -> None:
    global instruction_dict
    instruction_dict = build_dictionary(raw_instructions)
    assert between_path(path) == expected


@pytest.mark.parametrize(
    "path, expected",
    [
        ("+17,-161 from A", (10623, 13546)),
        ("-91,+60 from D", (10410, 13777)),
        ("+0,-0 from X", (10, 10)),
        ("+100,-100 from Z", (100, -100)),
        ("+56,+33 from Y", (58, 35)),
    ],
)
def test_relative_path(path: str, expected: Coord) -> None:
    global instruction_dict
    instruction_dict = build_dictionary(raw_instructions)
    assert relative_path(path) == expected


@pytest.mark.parametrize(
    "waypoint, expected",
    [
        ("A", (10606, 13707)),
        ("B", (10623, 13546)),
        ("C", (10410, 13777)),
        ("D", (10501, 13717)),
        ("E", (10379, 13888)),
        ("F", (9960, 13817)),
        ("SHOVEL", (10185, 13797)),
        ("X", (10, 10)),
        ("Y", (2, 2)),
        ("Z", (0, 0)),
    ],
)
def test_resolve_path(waypoint: str, expected: Coord) -> None:
    global instruction_dict
    instruction_dict = build_dictionary(raw_instructions)
    assert resolve_path(waypoint) == expected
