WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def distance_travelled(program: str) -> int:
    distance = 0
    current_waypoint = "r"
    for step in program:
        if step == current_waypoint:
            distance += 6
        else:
            distance += (WAYPOINTS[step] - WAYPOINTS[current_waypoint]) % 6
            current_waypoint = step
    return distance


def maximize_distance(program: str) -> str:
    new_program = ""
    for color in "rvbgyo":
        new_program += color * program.count(color)
    return new_program


def main() -> None:
    with open("day2_input.txt") as input:
        program = input.read().strip()
    print(f"Program Distance: {distance_travelled(program)}")
    new_program = maximize_distance(program)
    print(f"Optimized Program Distance: {distance_travelled(new_program)}")


if __name__ == "__main__":
    main()
