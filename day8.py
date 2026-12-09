import math


def extend_password(seed: str, length: int) -> str:
    if length == len(seed) + 1:
        return seed + seed[0]

    password = seed + seed[0]
    magnitude = 0
    iteration = 1
    while len(password) < length:
        iteration += 1
        if (mag := math.ceil(math.log10(len(password)))) > magnitude:
            print(f"Password length: {len(password)}, Iteration: {iteration}")
            magnitude = mag
        password = password + password[iteration * 2 - 2 : iteration - 2 : -1]

    return password


def generate_password(seed: str, start, length: int) -> str:
    needed_length = start + length - len(seed)
    needed_iterations = math.ceil((math.sqrt(1 + 8 * needed_length) - 1) / 2)

    print(f"Need to generate password up to length: {needed_iterations * 2}")
    password = extend_password(seed, needed_iterations * 2)

    final_iteration = password[needed_iterations - 1 : needed_iterations * 2 - 1]
    second_last_iteration = password[
        needed_iterations - 2 : (needed_iterations - 1) * 2 - 1
    ]
    password_end_reversed = (final_iteration + second_last_iteration)[-1::-1]

    final_total_length = len(seed) + (needed_iterations * (needed_iterations + 1) // 2)
    print(f"final_total_length: {final_total_length}")

    adjusted_start_index = start - 1 - (final_total_length - len(password_end_reversed))
    print(f"adjusted_start_index: {adjusted_start_index}")

    return password_end_reversed[adjusted_start_index : adjusted_start_index + length]


def main() -> None:
    with open("day8_input.txt") as input:
        raw_input = input.readlines()
    seed, start, length = [line.strip().split(": ")[1] for line in raw_input]
    print(f"Password: {generate_password(seed, int(start), int(length))}")


if __name__ == "__main__":
    main()
