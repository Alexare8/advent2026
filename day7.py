type Coord = tuple[int, int]


def parse_coord(coord_text: str) -> Coord:
    x, y = coord_text.split(",")
    return (int(x), int(y))


def between_path(path: str) -> Coord:
    waypoint_a, waypoint_b = path[8:].split(" and ")
    coord_a = resolve_path(waypoint_a)
    coord_b = resolve_path(waypoint_b)
    x = (coord_a[0] + coord_b[0]) // 2
    y = (coord_a[1] + coord_b[1]) // 2
    return (x, y)


def relative_path(path: str) -> Coord:
    relative_coord, waypoint = path.split(" from ")
    waypoint_coord = resolve_path(waypoint)
    relative_coord = parse_coord(relative_coord)
    x = waypoint_coord[0] + relative_coord[0]
    y = waypoint_coord[1] + relative_coord[1]
    return (x, y)


def resolve_path(waypoint: str) -> Coord:
    path = instruction_dict[waypoint]
    match path:
        case path if "at" in path:
            return parse_coord(path[3:])
        case path if "between" in path:
            return between_path(path)
        case path if "from" in path:
            return relative_path(path)
        case _:
            raise ValueError(f"Unable to resolve path: {path}")


def main() -> None:
    with open("day7_input.txt") as input:
        raw_instructions = input.readlines()
    instructions = [instruction.split(" is ") for instruction in raw_instructions]
    global instruction_dict
    instruction_dict = {target: path.strip() for target, path in instructions}
    print(f"SHOVEL is at {resolve_path('SHOVEL')}")


if __name__ == "__main__":
    main()
