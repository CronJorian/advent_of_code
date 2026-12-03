FILE_PATH = "../inputs/day03.txt"

with open(FILE_PATH, "r") as f:
    forest = [[tile == "#" for tile in row] for row in f]

size_max = min(len(forest), len(forest[0])) - 1
size_min = 1
size_current = size_min

counter = 0

while size_current <= size_max:
    for pos_row in range(len(forest) - size_current):
        for pos_col in range(len(forest[pos_row]) - size_current):
            if (
                forest[pos_row][pos_col]
                and forest[pos_row + size_current][pos_col]
                and forest[pos_row][pos_col + size_current]
                and forest[pos_row + size_current][pos_col + size_current]
            ):
                counter += 1
    size_current += 1

print(counter)

# part 2

size_max = min(len(forest), len(forest[0])) - 1
size_min = 1
size_current = size_min

counter = 0

while size_current <= size_max:
    for pos_row in range(len(forest) - size_current):
        for pos_col in range(len(forest[pos_row]) - size_current):
            for rotation in range(size_current):
                if (
                    forest[pos_row][pos_col + rotation]
                    and forest[pos_row + size_current - rotation][pos_col]
                    and forest[pos_row + rotation][pos_col + size_current]
                    and forest[pos_row + size_current][
                        pos_col + size_current - rotation
                    ]
                ):
                    counter += 1
    size_current += 1

print(counter)
