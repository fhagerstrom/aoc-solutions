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
    squares_found = set()

    max_width = max(x for x, y in tree_set) + 1
    max_height = max(y for x, y in tree_set) + 1

    # Detecting corners
    # for x, y in tree_set:
    #     remaining_horizontal = max_width - 1 - x
    #     remaining_vertical = max_height - 1 - y
    #     max_side_length = min(remaining_horizontal, remaining_vertical)

    #     # Does the following coordinates exist:
    #     # (x + d, y)
    #     # (x, y + d)
    #     # (x + d, y + d)
    #     for d in range(1, max_side_length + 1):
    #         if (x + d, y) in tree_set and (x, y + d) in tree_set and (x + d, y + d) in tree_set:
    #             square_count += 1

    # Detecting no matter rotation
    for x1, y1 in tree_set:
        for x2, y2 in tree_set:
            if (x1, y1) == (x2, y2):
                continue
            dx = x2 - x1
            dy = y2 - y1
            rotated_dx = -dy
            rotated_dy = dx

            x3 = x1 + rotated_dx
            y3 = y1 + rotated_dy

            x4 = x2 + rotated_dx
            y4 = y2 + rotated_dy

            if (x3, y3) in tree_set and (x4, y4) in tree_set:
                squares_found.add(frozenset([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))

    return len(squares_found)

trees = read_input()
result = count_squares(trees)
print(result)
