type Board = list[list[str]]


BASE_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


# This isn't enough information, see note in deduce_traces
def get_connections(board: Board, row, col: int) -> dict[str, str | None]:
    connections = {}

    if row - 1 >= 0 or (up := board[row - 1][col]) == "#":
        connections["up"] = None
    else:
        connections["up"] = up in "|F7"

    if col - 1 >= 0 or (left := board[row][col - 1]) == "#":
        connections["left"] = None
    else:
        connections["left"] = left in "-FL"

    if row + 1 < len(board) or (down := board[row + 1][col]) == "#":
        connections["down"] = None
    else:
        connections["down"] = down in "|LJ"

    if col + 1 < len(board[0]) or (right := board[row][col + 1]) == "#":
        connections["right"] = None
    else:
        connections["right"] = right in "-7J"

    return connections


def deduce_traces(broken_board: Board) -> Board:
    board = broken_board
    width = len(board[0])
    height = len(board)

    if board[0][0] == ".":
        board[0][0] = "F"
    if board[0][height - 1] != ".":
        board[0][height - 1] = "L"
    if board[width - 1][height - 1] != ".":
        board[width - 1][height - 1] = "J"
    if board[width - 1][0] != ".":
        board[width - 1][0] = "7"

    previous_board = []
    while previous_board != board:
        previous_board = board
        for row, line in enumerate(board):
            for column, trace in enumerate(line):
                if trace != ".":
                    continue
                conns = get_connections(board, row, column)

                # This connection information isn't detailed enough
                # I need to be able to distinguish between:
                # blocked connection (#, edge, ->F)
                # available connection (->J)
                # uncertain (.)
                valid_connections = sum(1 for connection in conns if connection)
                if valid_connections != 2:
                    continue
                fix = "."
                if conns["up"] and conns["down"]:
                    fix = "|"
                elif conns["left"] and conns["right"]:
                    fix = "-"
                elif conns["down"] and conns["right"]:
                    fix = "F"
                elif conns["up"] and conns["right"]:
                    fix = "L"
                elif conns["up"] and conns["left"]:
                    fix = "J"
                elif conns["down"] and conns["left"]:
                    fix = "7"

                board[row][column] = fix

        for line in board:
            print(line)
        print()

    return board


def print_time(board: Board) -> int:
    total_print_time = 0
    for row, line in enumerate(board):
        for column, trace in enumerate(line):
            if trace not in BASE_PRINT_TIME:
                continue
            position_factor = 1 + row + 1000 * column
            total_print_time += BASE_PRINT_TIME[trace] * position_factor
    return total_print_time


def main() -> None:
    with open("day9_input.txt") as input:
        raw_input = input.read()
    board = [[char for char in line.strip()] for line in raw_input]
    fixed_board = deduce_traces(board)
    time = print_time(fixed_board)

    for line in fixed_board:
        print(line)
    print(f"Repairing this board would take {time} microseconds.")


if __name__ == "__main__":
    main()


# TODO: fix neighbor information. See note in deduce_traces
