type Board = list[list[str]]


BASE_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


# I need to be able to distinguish between:
# blocked connection (#, edge, ->F)
# connection (->J)
# uncertain (.)
def get_neighbors(board: Board, row, col: int) -> dict[str, str]:
    neighbors = {}

    if row - 1 < 0 or (up := board[row - 1][col]) in "#-JL":
        neighbors["up"] = "blocked"
    elif up in "|F7":
        neighbors["up"] = "connected"
    else:
        neighbors["up"] = "unknown"

    if col - 1 < 0 or (left := board[row][col - 1]) in "#|7J":
        neighbors["left"] = "blocked"
    elif left in "-FL":
        neighbors["left"] = "connected"
    else:
        neighbors["left"] = "unknown"

    if row + 1 >= len(board) or (down := board[row + 1][col]) in "#-F7":
        neighbors["down"] = "blocked"
    elif down in "|LJ":
        neighbors["down"] = "connected"
    else:
        neighbors["down"] = "unknown"

    if col + 1 >= len(board[0]) or (right := board[row][col + 1]) in "#|FL":
        neighbors["right"] = "blocked"
    elif right in "-7J":
        neighbors["right"] = "connected"
    else:
        neighbors["right"] = "unknown"

    return neighbors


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

    changes_made = True
    iteration = 0
    while changes_made:
        iteration += 1
        print(f"iteration: {iteration}")
        previous_board = board.copy()

        for row, line in enumerate(board):
            for column, trace in enumerate(line):
                if trace != ".":
                    continue
                neighbors = get_neighbors(board, row, column)
                connected_sides = [
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state == "connected"
                ]
                unblocked_sides = [
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state != "blocked"
                ]
                if len(connected_sides) == 2:
                    print(f"Two connected sides at {row}, {column}")
                    connections = connected_sides
                elif len(unblocked_sides) == 2:
                    connections = unblocked_sides
                else:
                    continue

                fix = "."
                if "up" in connections and "down" in connections:
                    fix = "|"
                elif "left" in connections and "right" in connections:
                    fix = "-"
                elif "up" in connections and "left" in connections:
                    fix = "J"
                elif "down" in connections and "left" in connections:
                    fix = "7"
                elif "up" in connections and "right" in connections:
                    fix = "L"
                elif "down" in connections and "right" in connections:
                    fix = "F"

                board[row][column] = fix

        changes_made = board != previous_board
        print(f"changes_made: {changes_made}")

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
