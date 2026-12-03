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


def rearrange_program_and_calc_max_distance(program: str) -> tuple[str, int]:
    res = 0
    rearranged_program = ""
    global_waypoint_idx = 0

    instruction_dict: dict[str, int] = {}

    for instruction in program:
        if instruction in instruction_dict:
            instruction_dict[instruction] += 1
        else:
            instruction_dict[instruction] = 1

    for _ in range(len(program)):
        best_instruction = ""
        waypoint_index_of_best_instruction = -1
        max_distance = 0
        for key in instruction_dict.keys():
            if instruction_dict[key] == 0:
                continue
            local_waypoint_idx = global_waypoint_idx
            local_distance = 0
            while True:
                local_distance += 1
                local_waypoint_idx = (
                    local_waypoint_idx + 1) % len(waypoint_pattern)
                if key == waypoint_pattern[local_waypoint_idx]:
                    break
            if local_distance > max_distance:
                max_distance = local_distance
                best_instruction = key
                waypoint_index_of_best_instruction = local_waypoint_idx
        global_waypoint_idx = waypoint_index_of_best_instruction
        rearranged_program += best_instruction
        instruction_dict[best_instruction] -= 1
        res += max_distance

    return (rearranged_program, res)


class TestMain(unittest.TestCase):
    def test_1(self):
        self.assertEqual(rearrange_program_and_calc_max_distance(
            "rybryb"), ("rrbbyy", 32))

    def test_2(self):
        self.assertEqual(rearrange_program_and_calc_max_distance(
            "vrvbvg"), ("rvvvbg", 33))

    def test_3(self):
        self.assertEqual(rearrange_program_and_calc_max_distance(
            "groovyyoyo")[1], 55)

    def test_4(self):
        self.assertEqual(rearrange_program_and_calc_max_distance(
            "roygbvroygbvroygbv")[1], 103)


if __name__ == "__main__":
    # unittest.main()
    print(rearrange_program_and_calc_max_distance(puzzle_input))
