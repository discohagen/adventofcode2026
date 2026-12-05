import unittest
import os

with open(os.path.join(os.path.dirname(__file__), "puzzle_input")) as file:
    puzzle_input = file.read()


def calc_total_of_required_instructions(barcodes: str) -> int:
    res = 0

    long_barcode = ""

    for barcode in barcodes.splitlines():
        long_barcode += barcode

    for n in range(1, len(long_barcode) + 1):
        if fits(n, long_barcode):
            res += n
            break

    return res


def fits(slice_size: int, barcode: str) -> bool:
    for i in range(slice_size):
        slot = set(barcode[i::slice_size])
        slot.discard("?")
        if len(slot) > 1:
            return False
    return True


class TestMain(unittest.TestCase):
    def test_calc_total_of_required_instructions(self):
        self.assertEqual(calc_total_of_required_instructions("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""), 16)


if __name__ == "__main__":
    # unittest.main()
    print(calc_total_of_required_instructions(puzzle_input))
