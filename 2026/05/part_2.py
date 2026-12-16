import math
from collections import deque


def concatenate(display: str, button: str) -> str:
    if display == "0":
        return button[1:-1]
    return display + button[1:-1]


def multiply(display: str, button: str) -> str:
    display_int = int(display)
    return str(display_int * int(button[2:-1]))


def divide(display: str, button: str) -> str:
    display_int = int(display)
    divisor_int = int(button[2:-1])
    return str(int(math.floor(display_int / divisor_int)))


def substitute(display: str, button: str) -> str:
    original = button[1]
    replacement = button[4]
    return display.replace(original, replacement)


def octal(display: str) -> str:
    return format(int(display), "o")


def backspace(display: str) -> str:
    if display == "0" or len(display) <= 1:
        return "0"

    return display[:-1]


def execute_button(display: str, button: str) -> str:
    if "*" in button:
        new_display = multiply(display, button)
    elif "/" in button:
        new_display = divide(display, button)
    elif "->" in button:
        new_display = substitute(display, button)
    elif "oct" in button:
        new_display = octal(display)
    elif "bksp" in button:
        new_display = backspace(display)
    else:
        new_display = concatenate(display, button)

    if len(new_display) > 4:
        return display

    return new_display


assert execute_button("0", "[9]") == "9"
assert execute_button("9", "[*9]") == "81"
assert execute_button("9", "[/2]") == "4"
assert execute_button("9", "[oct]") == "11"
assert execute_button("999", "[bksp]") == "99"
assert execute_button("9", "[bksp]") == "0"
assert execute_button("0", "[bksp]") == "0"


def sum_displays(unique_displays: set[str]) -> int:
    total = 0
    for display in unique_displays:
        total += int(display)

    return total


def sum_unique_displays(buttons: list[str]) -> int:
    start_display = "0"
    visited_displays: set[str] = {start_display}
    queue = deque([start_display])

    while queue:
        display = queue.popleft()

        for button in buttons:
            new_display = execute_button(display, button)
            if new_display not in visited_displays:
                visited_displays.add(new_display)
                queue.append(new_display)

    return sum_displays(visited_displays)


buttons = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]


assert sum_unique_displays(buttons=buttons) == 35332647

with open("input.txt", "r") as button_file:
    buttons_from_input = [button.strip() for button in button_file.read().split(" ")]

print(sum_unique_displays(buttons_from_input))
