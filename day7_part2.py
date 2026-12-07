import re

import sympy as sp
from sympy.core.symbol import Symbol

symbols: dict[str, Symbol] = {}
equations = []


def parse_equations(instructions: list[str]) -> None:
    for instruction in instructions:
        match instruction:
            case instruction if "at" in instruction:
                point, x, y = re.split(r" is at |,", instruction)
                equations.append(sp.Eq(symbols[point + "x"], int(x)))
                equations.append(sp.Eq(symbols[point + "y"], int(y)))
            case instruction if "between" in instruction:
                point_a, point_b, point_c = re.split(r" is between | and ", instruction)
                equations.append(
                    sp.Eq(
                        symbols[point_a + "x"],
                        (symbols[point_b + "x"] + symbols[point_c + "x"]) / 2,
                    )
                )
                equations.append(
                    sp.Eq(
                        symbols[point_a + "y"],
                        (symbols[point_b + "y"] + symbols[point_c + "y"]) / 2,
                    )
                )
            case instruction if "from" in instruction:
                point_a, x, y, point_b = re.split(r" is |,| from ", instruction)
                equations.append(
                    sp.Eq(symbols[point_a + "x"], int(x) + symbols[point_b + "x"])
                )
                equations.append(
                    sp.Eq(symbols[point_a + "y"], int(y) + symbols[point_b + "y"])
                )
            case _:
                raise ValueError(f"Unable to parse equation: {instruction}")


def populate_symbols(instructions: list[str]) -> None:
    for instruction in instructions:
        waypoints = [part for part in instruction.split() if part.isupper()]
        for waypoint in waypoints:
            if waypoint not in symbols:
                x, y = waypoint + "x", waypoint + "y"
                symbols[x] = sp.symbols(x)
                symbols[y] = sp.symbols(y)


def main() -> None:
    with open("day7_input.txt") as input:
        raw_instructions = input.read()
    instructions = [
        instruction for instruction in raw_instructions.split("\n") if instruction
    ]
    populate_symbols(instructions)
    print("Symbols Populated")
    parse_equations(instructions)
    print("Equations Parsed")

    symbol_list = list(symbols.values())
    results = sp.solve(equations, symbol_list)
    print(f"Shovel is at {results[symbols['SHOVELx']]}, {results[symbols['SHOVELy']]}")
    print(
        f"Quantum Uncertainty is at {results[symbols['Xx']]}, {results[symbols['Xy']]}"
    )


if __name__ == "__main__":
    main()
