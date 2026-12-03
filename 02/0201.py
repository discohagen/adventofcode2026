import unittest
import os

with open(os.path.join(os.path.dirname(__file__), "puzzle_input")) as file:
    puzzle_input = file.read()

waypoint = {
    "red": "r",
    "orange": "o",
    "yellow": "y",
    "green": "g",
    "blue": "b",
    "violet": "v"
}

waypoint_pattern = waypoint["red"] + waypoint["orange"] + \
    waypoint["yellow"] + waypoint["green"] + \
    waypoint["blue"] + waypoint["violet"]


def calc_distance(program: str) -> int:
    waypoint_idx = 0
    res = 0

    for instruction in program:
        while True:
            res += 1
            waypoint_idx = (waypoint_idx + 1) % len(waypoint_pattern)
            if instruction == waypoint_pattern[waypoint_idx]:
                break

    return res


class TestMain(unittest.TestCase):
    def test_1(self):
        self.assertEqual(calc_distance("obbvb"), 16)

    def test_2(self):
        self.assertEqual(calc_distance("roygbv"), 11)

    def test_3(self):
        self.assertEqual(calc_distance("vbgyor"), 30)

    def test_4(self):
        self.assertEqual(calc_distance("vvvvvv"), 35)


if __name__ == "__main__":
    # unittest.main()
    print(calc_distance(puzzle_input))
