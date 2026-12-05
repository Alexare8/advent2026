def fit_instruction(partial_barcode: str) -> int | None:
    characters = set(partial_barcode)
    characters.discard("?")
    if len(characters) <= 1:
        return 1

    segment_length = 2
    while segment_length <= len(partial_barcode):
        segments = [
            partial_barcode[i : i + segment_length].ljust(segment_length, "?")
            for i in range(0, len(partial_barcode), segment_length)
        ]
        if all(
            compare_segments(seg_a, seg_b) for seg_a in segments for seg_b in segments
        ):
            return segment_length
        segment_length += 1

    return None


def compare_segments(seg_a, seg_b: str) -> bool:
    for i in range(len(seg_a)):
        if seg_a[i] != "?" and seg_b[i] != "?" and seg_a[i] != seg_b[i]:
            return False
    return True


def main() -> None:
    with open("day4_input.txt") as input:
        raw_barcode = input.read()
        barcodes = raw_barcode.split()
        huge_barcode = "".join(barcodes)
    instructions = 0
    for barcode in barcodes:
        result = fit_instruction(barcode)
        if result == None:
            print(f"Couldn't fit instruction for {barcode}")
        else:
            instructions += result
    print(f"Instructions Needed: {instructions}")
    print(f"Huge Barcode: {fit_instruction(huge_barcode)}")


if __name__ == "__main__":
    main()
