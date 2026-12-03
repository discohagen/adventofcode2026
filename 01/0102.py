import os
import sys

test_input = "test_input_01"
puzzle_input = "puzzle_input_01"

filename = os.path.join(os.path.dirname(__file__), puzzle_input)

file = open(filename, "r")

index_dict: dict[int, int] = {}

for line in file:
    index = int(line.strip())

    if index not in index_dict:
        index_dict[index] = 1
    else:
        index_dict[index] = index_dict[index] + 1

file.close()

most_common_ids: list[tuple[int, int]] = []
no_bottom = 3

for _ in range(no_bottom):
    best_item = None
    best_count = sys.maxsize
    for item in index_dict:
        if index_dict[item] < best_count:
            best_item = item
            best_count = index_dict[item]
    if best_item is None:
        print(f"fewer then {no_bottom} distinct items in input")
        break
    most_common_ids.append((best_item, best_count))
    del index_dict[best_item]

res = 1

for item in most_common_ids:
    res *= item[0]

print(res)
