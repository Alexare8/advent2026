from collections import Counter
from functools import reduce


def most_common(ids: Counter) -> int:
    most_common = [id[0] for id in ids.most_common(3)]
    print(f"Most Common: {most_common}")
    return reduce(lambda x, y: x * y, most_common)


def least_common(ids: Counter) -> int:
    least_common = [id[0] for id in ids.most_common()[-3:]]
    print(f"Least Common: {least_common}")
    return reduce(lambda x, y: x * y, least_common)


def main() -> None:
    with open("day1_input.txt") as input:
        id_list = [int(line.strip()) for line in input]
    ids = Counter(id_list)
    print(most_common(ids))
    print(least_common(ids))


if __name__ == "__main__":
    main()
