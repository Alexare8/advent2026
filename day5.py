import re
from collections.abc import Callable
from itertools import permutations

PATTERN = re.compile(
    r"\[(?P<append>\d)\]|"
    r"\[\*(?P<multiply>\d)\]|"
    r"\[/(?P<divide>\d)\]|"
    r"\[(?P<substitute>\d->\d)\]|"
    r"\[(?P<octal>oct)\]|"
    r"\[(?P<backspace>bksp)\]"
)


def register_operation(button: str) -> Callable:
    m = PATTERN.match(button)
    if m == None:
        raise ValueError(f"Unknown button: {button}")
    match m.lastgroup:
        case "append":
            button_num = int(m.group("append"))
            name = f"append {button_num}"
            function = append(button_num)
        case "multiply":
            button_num = int(m.group("multiply"))
            name = f"multiply by {button_num}"
            function = multiply(button_num)
        case "divide":
            button_num = int(m.group("divide"))
            name = f"divide by {button_num}"
            function = divide(button_num)
        case "substitute":
            button_text = m.group("substitute")
            button_digits = button_text.split("->")
            name = f"substitute {m.group('substitute')}"
            function = substitute(*button_digits)
        case "octal":
            name = "octal"
            function = octal
        case "backspace":
            name = "backspace"
            function = backspace
        case _:
            raise ValueError(f"Unknown button: {button}")

    return function


def append(button_num: int) -> Callable[[int], int]:
    def apply_append(display_num: int) -> int:
        if display_num == 0:
            return button_num
        return int(f"{display_num}{button_num}")

    return apply_append


def multiply(button_num: int) -> Callable[[int], int]:
    def apply_multiply(display_num: int) -> int:
        return display_num * button_num

    return apply_multiply


def divide(button_num: int) -> Callable[[int], int]:
    def apply_divide(display_num: int) -> int:
        return display_num // button_num

    return apply_divide


def substitute(old_digit, new_digit: str) -> Callable[[int], int]:
    def apply_substitute(display_num: int) -> int:
        display_text = list(str(display_num))
        display_text = [
            new_digit if digit == old_digit else digit for digit in display_text
        ]
        return int("".join(display_text))

    return apply_substitute


def octal(display_num: int) -> int:
    octal_text = oct(display_num)
    return int(octal_text[2:])


def backspace(display_num: int) -> int:
    display_text = str(display_num)[:-1]
    if len(display_text) == 0:
        return 0
    return int(display_text)


def main() -> None:
    operations = []
    with open("day5_input.txt") as input:
        raw_buttons = input.read()
    for button in raw_buttons.split():
        operations.append(register_operation(button))
    display_states = {0}
    for _ in range(3):
        new_display_states = set()
        for state in display_states:
            for operation in operations:
                new_display_states.add(operation(state))
        display_states = new_display_states
    print(f"{len(display_states)} unique display states reached.")
    print(f"Total: {sum(display_states)}")


if __name__ == "__main__":
    main()
