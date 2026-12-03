def count_squares(raw_map: str) -> int:
    map = raw_map.split()
    map_width = len(map[0])
    map_height = len(map)
    squares = 0
    for row in range(len(map)):
        for column in range(len(map[row])):
            search_size = 1
            while search_size + row < map_height and search_size + column < map_width:
                if (
                    map[row][column] == "#"
                    and map[row][column + search_size] == "#"
                    and map[row + search_size][column + search_size] == "#"
                    and map[row + search_size][column] == "#"
                ):
                    squares += 1
                search_size += 1
    return squares


def advanced_count_squares(raw_map: str) -> int:
    map = raw_map.split()
    map_width = len(map[0])
    map_height = len(map)
    squares = 0
    for row in range(len(map)):
        for column in range(len(map[row])):
            search_size = 1
            while search_size + row < map_height and search_size + column < map_width:
                skew = 0
                while skew < (search_size):
                    if (
                        map[row][column + skew] == "#"
                        and map[row + skew][column + search_size] == "#"
                        and map[row + search_size][column + search_size - skew] == "#"
                        and map[row + search_size - skew][column] == "#"
                    ):
                        squares += 1
                    skew += 1
                search_size += 1
    return squares


def main() -> None:
    with open("day3_input.txt") as input:
        map = input.read()
    print(f"Basic Squares: {count_squares(map)}")
    print(f"Advanced Squares: {advanced_count_squares(map)}")


if __name__ == "__main__":
    main()
