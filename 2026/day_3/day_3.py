def read_input():
    trees = []
    # Read input given from text file
    with open("2026\\day_3\\day_3_input.txt", "r") as input:
        data = input.read().splitlines()
        for y, row in enumerate(data):
            for x, col in enumerate(row):
                if col == "#":
                    coords = (x, y)
                    trees.append(coords)
    return trees

def count_squares(trees):
    tree_set = set(trees)
    square_count = 0

    max_width = max(x for x, y in tree_set) + 1
    max_height = max(y for x, y in tree_set) + 1
    for x, y in tree_set:
        remaining_horizontal = max_width - 1 - x
        remaining_vertical = max_height - 1 - y
        max_side_length = min(remaining_horizontal, remaining_vertical)

        # Does the following coordinates exist:
        # (x + d, y)
        # (x, y + d)
        # (x + d, y + d)
        for d in range(1, max_side_length + 1):
            if (x + d, y) in tree_set and (x, y + d) in tree_set and (x + d, y + d) in tree_set:
                square_count += 1

    return square_count

def part_one():
    trees = read_input()
    result = count_squares(trees)
    print(result)

part_one()
