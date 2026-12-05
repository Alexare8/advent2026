from itertools import permutations


def fix_barcode(partial_barcode: str) -> int:
    characters = set(partial_barcode)
    characters.discard("?")
    if len(characters) <= 1:
        return 1

    potential_instructions = ["".join(p) for p in permutations(characters)]
    while len(potential_instructions[0]) <= len(partial_barcode):
        new_potential_instructions = []
        for instruction in potential_instructions:
            if check_instructions(partial_barcode, instruction):
                return len(instruction)
            for char in characters:
                new_potential_instructions.append(instruction + char)
        potential_instructions = new_potential_instructions

    return 0


def check_instructions(partial_barcode: str, instructions: str) -> bool:
    reconstruction = ""
    while len(reconstruction) < len(partial_barcode):
        reconstruction += instructions
    reconstruction = reconstruction[: len(partial_barcode)]
    for i in range(len(partial_barcode)):
        if partial_barcode[i] != "?" and partial_barcode[i] != reconstruction[i]:
            return False
    return True


def main() -> None:
    with open("day4_input.txt") as input:
        barcodes = input.readlines()
    instructions = 0
    for partial_code in barcodes:
        instructions += fix_barcode(partial_code)
    print(f"Instructions Needed: {instructions}")


if __name__ == "__main__":
    main()
