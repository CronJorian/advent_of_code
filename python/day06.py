FILE_PATH = "../inputs/day06.txt"

with open(FILE_PATH) as f:
    instructions = f.read()

TEST_INPUT = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def parseInstructions(input: str):
    connections: dict[int, set[int]] = {}

    for instruction in input.splitlines():
        start, targets = instruction.split("-")
        start = int(start)

        targets = [int(target) for target in targets.split(",")]

        if start not in connections:
            connections[start] = set(targets)
        else:
            connections[start].update(targets)

        for target in targets:
            if target not in connections:
                connections[target] = {start}
            else:
                connections[target].add(start)

    return connections


def setupBoard(connections: dict[int, set[int]]):
    cells = len(connections)
    size = int(cells**0.5)
    board: list[list[int | None]] = [[None] * size for _ in range(size)]

    ids: dict[int, set[int]] = {2: set(), 3: set(), 4: set()}

    for start, targets in connections.items():
        num_connections = len(targets)
        if num_connections == 2:
            ids[2].add(start)
        elif num_connections == 3:
            ids[3].add(start)
        else:
            ids[4].add(start)

    board[0][0] = ids[2].pop()
    unchecked_fields = [(1, 0), (0, 1)]
    placed_ids = {board[0][0]}

    while len(unchecked_fields):
        i, j = unchecked_fields.pop(0)
        if board[i][j]:
            placed_ids.add(board[i][j])
            continue

        top = board[i - 1][j] if i > 0 else None
        right = board[i][j + 1] if (j + 1) < size else None
        btm = board[i + 1][j] if (i + 1) < size else None
        left = board[i][j - 1] if j > 0 else None

        neighbors = [connections[n] for n in [top, right, btm, left] if n]
        options: set[int] = set.intersection(*neighbors).difference(placed_ids)

        board[i][j] = options.pop()

        placed_ids.add(board[i][j])

        if not top and i != 0:
            unchecked_fields.append((i - 1, j))
        if not right and j != size - 1:
            unchecked_fields.append((i, j + 1))
        if not btm and i != size - 1:
            unchecked_fields.append((i + 1, j))
        if not left and j != 0:
            unchecked_fields.append((i, j - 1))
    return board


connections = parseInstructions(instructions)
board = setupBoard(connections)
print(board[(len(board) - 1) // 2][(len(board) - 1) // 2])

# part 2
# checking manually which of the rotations and offset movement lines up with the example values
# for that rotation simply adding the required offset
board_rot90 = list(zip(*board[::-1]))
board_rot180 = list(zip(*board_rot90[::-1]))
board_rot270 = list(zip(*board_rot180[::-1]))

for b in [board, board_rot90, board_rot180, board_rot270]:
    v1 = None
    v2 = None
    v3 = None
    target = None
    for i, row in enumerate(b):
        for j, cell in enumerate(row):
            if cell == 1:
                v1 = (i, j)
            if cell == 2:
                v2 = (i, j)
            if cell == 3:
                v3 = (i, j)
            if cell == 2026:
                v4 = (i, j)
    print(1, v1)
    print(2, v2)
    print(3, v3)
    print(2026, v4)
    print()
