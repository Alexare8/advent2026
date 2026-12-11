type Board = list[list[str]]


BASE_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

TRACE_CONNECTIONS = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}

REVERSE_DIR = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left",
}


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
    board = [line.copy() for line in broken_board]
    width = len(board[0])
    height = len(board)

    if board[0][0] == ".":
        board[0][0] = "F"
    if board[height - 1][0] == ".":
        board[height - 1][0] = "L"
    if board[height - 1][width - 1] == ".":
        board[height - 1][width - 1] = "J"
    if board[0][width - 1] == ".":
        board[0][width - 1] = "7"

    changes_made = True
    while changes_made:
        previous_board = [line.copy() for line in board]

        for row, line in enumerate(board):
            for column, trace in enumerate(line):
                if trace != ".":
                    continue
                neighbors = get_neighbors(board, row, column)
                connected_sides = {
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state == "connected"
                }
                available_sides = {
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state != "blocked"
                }
                if len(connected_sides) == 2:  # the connection is already determined
                    connections = connected_sides  # or
                elif len(available_sides) == 2:  # there's only one connection possible
                    connections = available_sides
                else:  # else
                    continue  # not decidable

                for trace, conn_list in TRACE_CONNECTIONS.items():
                    if connections == conn_list:
                        board[row][column] = trace

        changes_made = board != previous_board

    return board


def traverse_loop(board: Board) -> Board:
    origin = None
    obstructions = 0
    for row, line in enumerate(board):
        for column, trace in enumerate(line):
            if trace == "#":
                obstructions += 1
            elif origin == None and trace != ".":
                origin = (row, column)

    if origin == None:
        raise ValueError("Failed to find starting trace on board")

    loop_length = len(board) * len(board[0]) - obstructions
    print(f"loop_length: {loop_length}")
    neighbors = get_neighbors(board, *origin)
    initial_dir = REVERSE_DIR[
        next(neighbor for neighbor, state in neighbors.items() if state == "connected")
    ]
    initial_visited = []
    guess_stack = []
    guess_stack.append((board, origin, initial_dir, 0, initial_visited))
    while len(guess_stack) > 0:
        current_board, location, last_dir, path_length, visited = guess_stack.pop()
        row, column = location
        trace = current_board[row][column]
        wrong_guess = False
        # keep stepping through known traces until we finish or need to guess
        while trace != ".":
            if (row, column) == origin:
                if path_length == loop_length:
                    return current_board  # Success, loop complete
                elif path_length != 0:
                    print(
                        f"{(row, column)}, path_length: {path_length}, \033[33mreached origin with wrong length\033[0m"
                    )
                    wrong_guess = True
                    break  # On origin but length is wrong, quit to next guess
                elif (row, column) in visited:
                    print(f"{(row, column)}, \033[31mreached visited cell again\033[0m")
                    wrong_guess = True
                    break  # This shouldn't be possible

            visited.append((row, column))

            # Find the two connedted directions
            possible_steps = TRACE_CONNECTIONS[trace].copy()
            possible_steps.remove(REVERSE_DIR[last_dir])

            # Step in the direction we didn't arrive from
            dir = possible_steps.pop()
            if dir == "up":
                row -= 1
            elif dir == "down":
                row += 1
            elif dir == "left":
                column -= 1
            else:  # dir == "right"
                column += 1

            # Update our current state, then loop to next step
            path_length += 1
            last_dir = dir
            trace = current_board[row][column]

        if wrong_guess:
            continue

        # We are on an unknown trace, so we need to guess what it might be
        neighbors = get_neighbors(current_board, row, column)
        connected = {
            neighbor
            for neighbor, state in neighbors.items()
            if neighbor != REVERSE_DIR[last_dir] and state == "connected"
        }

        # If 2 traces were connected to this ".", the deduce step would have filled it
        # So this board must be malformed somehow
        if len(connected) > 1:
            print("\033[31mbad grid, abandon guess\033[0m")
            continue

        # Otherwise, find the available connections
        else:
            connections = {
                neighbor
                for neighbor, state in neighbors.items()
                if neighbor != REVERSE_DIR[last_dir] and state != "blocked"
            }
        # And match them to each potentially correct trace
        trace_guess = ""
        for connection in connections:
            connns = {connection, REVERSE_DIR[last_dir]}
            trace_guess = next(
                possible_trace
                for possible_trace, trace_conns in TRACE_CONNECTIONS.items()
                if trace_conns == connns
            )

            guess_board = [line.copy() for line in current_board]
            guess_board[row][column] = trace_guess
            improved_guess_board = deduce_traces(guess_board)
            guess_stack.append(
                (improved_guess_board, (row, column), last_dir, path_length, visited)
            )
            print(f"Guessing that {(row, column)} is '{trace_guess}'")

        # If no appropriate connection is found for this ".", the iteraiton
        # ends without adding to the stack, and the loop moves on

    raise RuntimeError("Failed to find complete loop.")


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
    lines = [line.strip() for line in raw_input.strip().split("\n")]
    board = [[char for char in line] for line in lines]
    partial_board = deduce_traces(board)
    print(
        f"Repairing partial board would take {print_time(partial_board)} microseconds"
    )

    fixed_board = traverse_loop(partial_board)

    for line in fixed_board:
        print("".join(line))
    print(f"Repairing this board would take {print_time(fixed_board)} microseconds.")


if __name__ == "__main__":
    main()
