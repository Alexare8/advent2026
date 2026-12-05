from itertools import permutations


def fix_barcode(partial_barcode: str) -> int:
    characters = set(partial_barcode)
    characters.discard("?")
    if len(characters) <= 1:
        return 1

    instruction_length = len(characters)
    char_pools = set("".join(characters))
    while instruction_length <= len(partial_barcode):
        new_char_pools = set()
        for pool in char_pools:
            for char in characters:
                new_char_pools.add(pool + char)
        char_pools = new_char_pools
        potential_instructions = []
        for pool in char_pools:
            potential_instructions.extend(["".join(p) for p in permutations(pool)])
        for instruction in potential_instructions:
            if check_instructions(partial_barcode, instruction):
                return len(instruction)

        instruction_length += 1

    return 0


def check_instructions(partial_barcode: str, instruction: str) -> bool:
    reconstruction = ""
    while len(reconstruction) < len(partial_barcode):
        reconstruction += instruction
    reconstruction = reconstruction[: len(partial_barcode)]
    for i in range(len(partial_barcode)):
        if partial_barcode[i] != "?" and partial_barcode[i] != reconstruction[i]:
            return False
    return True


def main() -> None:
    with open("day4_input.txt") as input:
        barcodes = input.readlines()
    instructions = 0
    complete = 0
    for partial_code in barcodes:
        instructions += fix_barcode(partial_code.strip())
        complete += 1
        print(f"{complete} complete.")
    print(f"Instructions Needed: {instructions}")


if __name__ == "__main__":
    main()
