import unittest
import os

with open(os.path.join(os.path.dirname(__file__), "puzzle_input")) as file:
    puzzle_input = file.read()


def count_squares(_map_str: str) -> int:
    # lists squares depicted by a list of the coordinates of the corners depicted by tuples
    # for example:
    # [ # all squares
    #   [ # one square
    #       (ax, ay), (bx, by), (cx, cy), (dx, dy)
    #   ],
    #   ...
    # ]
    found_squares: list[list[tuple[int, int]]] = []

    _map = _map_str.splitlines()
    lower_bound = 0
    upper_bound = len(_map) - 1

    for ay in range(len(_map)):
        for ax in range(len(_map[ay])):
            if _map[ay][ax] != "#":
                continue

            # tree A found
            by = ay
            # print(f"Point A found at: {ax}, {ay}")

            while by <= upper_bound:
                bx = ax
                if by == ay:
                    bx += 1
                while bx <= upper_bound:
                    if _map[by][bx] == '#':
                        # tree B found
                        # print(f"Point B found at: {bx}, {by}")
                        abx, aby = bx - ax, by - ay

                        for n in range(2):
                            match n:
                                case 0:
                                    # check in 90 degrees clockwise:
                                    cx = ax + aby
                                    cy = ay + -1 * abx
                                case 1:
                                    # check in 90 degrees counterclockwise:
                                    cx = ax + -1 * aby
                                    cy = ay + abx
                                case _:
                                    raise Exception

                            if cx >= lower_bound and cx <= upper_bound and cy >= lower_bound and cy <= upper_bound:
                                if _map[cy][cx] == "#":
                                    # tree C found
                                    # print(f"Point C found at: {cx}, {cy}")
                                    acx = cx - ax
                                    acy = cy - ay
                                    dx = bx + acx
                                    dy = by + acy

                                    if dx >= lower_bound and dx <= upper_bound and dy >= lower_bound and dy <= upper_bound:
                                        if _map[dy][dx] == "#":
                                            # tree D found
                                            # there is a square, but maybe we already found it?
                                            # print(
                                            #     f"Point D found at: {dx}, {dy}")
                                            possible_square = [
                                                (ax, ay), (bx, by), (cx, cy), (dx, dy)]
                                            possible_square.sort()
                                            # print(
                                            #     f"A square was found with sorted coordinates: {possible_square}")
                                            if possible_square not in found_squares:
                                                # print(
                                                #     f"The square seems new and will be added")
                                                found_squares.append(
                                                    possible_square)

                    bx += 1
                by += 1

    return len(found_squares)


class TestMain(unittest.TestCase):
    def test_1(self):
        self.assertEqual(count_squares("""#...#
.....
.....
.....
#...#"""), 1)

    def test_2(self):
        self.assertEqual(count_squares(""".#...
....#
.....
#....
...#."""), 1)

    def test_3(self):
        self.assertEqual(count_squares("""..#..
.....
#...#
.....
..#.."""), 1)

    def test_4(self):
        self.assertEqual(count_squares("""....#..
.......
#......
.......
......#
.......
..#...."""), 1)

    def test_5(self):
        self.assertEqual(count_squares("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""), 6)

    def test_6(self):
        self.assertEqual(count_squares("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""), 6)

    def test_7(self):
        self.assertEqual(count_squares("""#.###
.##.#
##.##
.#.#.
.##.#"""), 5)

    def test_8(self):
        self.assertEqual(count_squares("""#######
#######
#######
#######
#######
#######
#######"""), 196)


if __name__ == "__main__":
    # unittest.main()
    print(count_squares(puzzle_input))
