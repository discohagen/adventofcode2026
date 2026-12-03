import unittest
import os

with open(os.path.join(os.path.dirname(__file__), "puzzle_input")) as file:
    puzzle_input = file.read()


def count_squares(map: str) -> int:
    res = 0

    # loop over each char of each line
    # if a tree (#) is found check simultaneously in the three directions not already checked, i.e. right, diagonally bottom-right and bottom, as long as there a characters in these directions if all directions have a tree (#) at the same distance to the found tree. if that check is true one square was found and needs to be added to the total

    # assume map is n x n

    lines = map.splitlines()
    max_idx = len(lines) - 1

    for global_line_idx in range(len(lines)):
        line = lines[global_line_idx]
        for global_position_idx in range(len(line)):
            position = line[global_position_idx]
            if position == "#" and global_line_idx < max_idx and global_position_idx < max_idx:
                local_line_idx = global_line_idx + 1
                local_position_idx = global_position_idx + 1
                while local_line_idx <= max_idx and local_position_idx <= max_idx:
                    if "#" == lines[global_line_idx][local_position_idx] == lines[local_line_idx][local_position_idx] == lines[local_line_idx][global_position_idx]:
                        res += 1
                    local_line_idx += 1
                    local_position_idx += 1

    return res


class TestMain(unittest.TestCase):
    def test_1(self):
        self.assertEqual(count_squares("""#...#
.....
.....
.....
#...#"""), 1)

    def test_2(self):
        self.assertEqual(count_squares(""".#..#
.....
.....
.#..#
....."""), 1)

    def test_3(self):
        self.assertEqual(count_squares(""".....
.....
.##..
.##..
....."""), 1)

    def test_4(self):
        self.assertEqual(count_squares("""#.###
.##.#
##.##
.#.#.
.##.#"""), 1)

    def test_5(self):
        self.assertEqual(count_squares("""#..#
.##.
.##.
#..#"""), 2)

    def test_6(self):
        self.assertEqual(count_squares("""#...#
.....
..#.#
.....
#.#.#"""), 2)

    def test_7(self):
        self.assertEqual(count_squares("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""), 2)

    def test_8(self):
        self.assertEqual(count_squares(""".##..
.##.#
.....
#.##.
..##."""), 2)

    def test_9(self):
        self.assertEqual(count_squares("""#.#.#
.....
#.#.#
.....
#.#.#"""), 5)

    def test_10(self):
        self.assertEqual(count_squares("""#####
#####
#####
#####
#####"""), 30)


if __name__ == "__main__":
    # unittest.main()
    print(count_squares(puzzle_input))
