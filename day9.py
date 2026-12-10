type Board = list[list[str]]


BASE_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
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
    board = broken_board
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
                connected_sides = [
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state == "connected"
                ]
                available_sides = [
                    neighbor
                    for neighbor, state in neighbors.items()
                    if state != "blocked"
                ]
                if len(connected_sides) == 2:       # the connection is already determined
                    connections = connected_sides   # or
                elif len(available_sides) == 2:     # there's only one connection possible
                    connections = available_sides
                else:                               # else
                    continue                        # not decidable

                # TODO make this a lookup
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
                else: # "down" in connections and "right" in connections:
                    fix = "F"

                board[row][column] = fix

        changes_made = board != previous_board

    return board


def traverse_loop(board: Board) -> (Board):
    origin = (-1, -1)
    for row, line in enumerate(board):
        done = False
        for column, trace in enumerate(line):
            if trace not in ".#":
                origin = (row, column)
                done = True
                break
        if done:
            break
    #TODO: count obstructions in this loop

    loop_length = # TODO board size - obstructions
    guess_stack = []
    neighbors = get_neighbors(board, *origin)
    last_dir = next(neighbor for neighbor, state in neighbors.items() if neighbor == "connected")
    guess_stack.append((board, origin, last_dir, 0))
    while len(guess_stack) > 0:
        current_board, location, last_dir, path_length = guess_stack.pop()
        row, column = location
        trace = current_board[row][column]
        wrong_guess = False
        while trace != ".": # keep stepping until we finish or need to guess
            #TODO: this is broken. starts on origin with wrong path_length, gives up immediately
            if location == origin:
                if path_length == loop_length:
                    return current_board
                else:   # On origin but length is wrong, quit to next guess
                    wrong_guess = True
                    break

            if trace == "|":
                possible_steps = ["up", "down"]
            elif trace == "-":
                possible_steps = ["left", "right"]
            elif trace == "F":
                possible_steps = ["down", "right"]
            elif trace == "L":
                possible_steps = ["up", "right"]
            elif trace == "J":
                possible_steps = ["up", "left"]
            else: # trace == "7"
                possible_steps = ["down", "left"]
                                            # TODO change both of these sets of ifs into lookups
            possible_steps.remove(reverse_dir[last_dir])
            dir = possible_steps[0]
            if dir == "up":
                row -= 1
            elif dir == "down":
                row += 1
            elif dir == "left":
                column -= 1
            else: #dir == "right"
                column += 1

            path_length += 1
            last_dir = dir
            trace = current_board[row][column]

        if wrong_guess:
            continue

        #Currently on unknown trace, add each possible guess to the queue
        neighbors = get_neighbors(current_board, row, column)
        possible_connections = [neighbor for neighbor, state in neighbors.items() if neighbor != reverse_dir[last_dir] and state != "blocked"]
        for connection in possible_connections:
            connections = [connection, reverse_dir[last_dir]]
            trace_guess = ""
            for possible_trace, trace_connections in trace_connections.items():
                if connections == trace_connections:
                    trace_guess = possible_trace
            guess_board = [line.copy() for line in current_board]
            guess_board[row][column] = trace_guess
            guess_stack.append((guess_board, (row, column), last_dir, path_length))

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
    fixed_board = traverse_loop(partial_board)
    time = print_time(fixed_board)

    for line in fixed_board:
        print("".join(line))
    print(f"Repairing this board would take {time} microseconds.")


if __name__ == "__main__":
    main()
