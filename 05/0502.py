import unittest
import re

buttons = [
    "[1]",  # if screen is 0 change to 1, else append 1
    "[*6]",  # multiply the value on screen with 6
    "[8]",  # if screen is 0 change to 8, else append 8
    "[0->5]",  # change all instances of digit 0 on screen to 5
    "[/3]",  # divide the value on screen by 3 rounded down to the nearest integer
    "[oct]",  # treat the value on screen as decimal and convert to octal notation
    "[bksp]",  # if screen is single digit set to 0, else remove the rightmost digit
    "[1->9]",  # change all instances of digit 1 on screen to 9
    "[*7]",  # multiply the value on screen with 7
]


def sum_every_number_reachable(buttons: list[str]) -> int:
    seen = {0}
    todo = [0]

    while len(todo) > 0:
        current = todo.pop()
        for button in buttons:
            new = press(button, current)
            if new > 9_999:
                continue
            if new not in seen:
                seen.add(new)
                todo.append(new)

    return sum(seen)


def press(button: str, screen: int) -> int:
    if m := re.fullmatch(r"\[(\d)\]", button):
        digit: str = m.group(1)
        if screen == 0:
            screen = int(digit)
        else:
            screen = int(str(screen) + digit)
    elif m := re.fullmatch(r"\[\*(\d)\]", button):
        digit: str = m.group(1)
        screen *= int(digit)
    elif m := re.fullmatch(r"\[/(\d)\]", button):
        digit: str = m.group(1)
        screen = screen // int(digit)
    elif m := re.fullmatch(r"\[\d->\d\]", button):
        digits: list[str] = re.findall(r"\d", button)
        screen = int(str(screen).replace(digits[0], digits[1]))
    elif re.fullmatch(r"\[oct\]", button):
        screen = int(format(screen, "o"))
    elif re.fullmatch(r"\[bksp\]", button):
        if len(str(screen)) == 1:
            screen = 0
        else:
            screen = int(str(screen)[:-1])
    else:
        print(button)
        raise ValueError
    return screen


class TestMain(unittest.TestCase):
    def test_sum_every_number_reachable(self):
        self.assertEqual(sum_every_number_reachable(
            ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]), 35_332_647)


if __name__ == "__main__":
    # unittest.main()
    print(sum_every_number_reachable(buttons))
