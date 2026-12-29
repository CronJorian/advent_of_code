import re

FILE_PATH = "../inputs/day07.txt"

with open(FILE_PATH) as f:
    INSTRUCTIONS = f.read()

TEST_INPUT = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


RE_AT = r"(?P<a>\w+) is at (?P<x>[+-]?\d+),(?P<y>[+-]?\d+)"
RE_BETWEEN = r"(?P<a>\w+) is between (?P<b>\w+) and (?P<c>\w+)"
RE_FROM = r"(?P<a>\w+) is (?P<x>[+-]?\d+),(?P<y>[+-]?\d+) from (?P<b>\w+)"


def readKeys(input: str) -> set[str]:
    keys = set()
    for line in input.splitlines():
        if match := re.match(RE_AT, line):
            keys.add(match.group("a"))
        elif match := re.match(RE_BETWEEN, line):
            keys.add(match.group("a"))
            keys.add(match.group("b"))
            keys.add(match.group("c"))
        elif match := re.match(RE_FROM, line):
            keys.add(match.group("a"))
            keys.add(match.group("b"))
    return keys


def setupMatrix(
    input: str,
) -> tuple[list[list[float]], list[tuple[float, float]], list[str]]:
    keys = sorted(readKeys(input))
    instructions = input.splitlines()

    A: list[list[float]] = [[0] * len(keys) for _ in instructions]
    B: list[tuple[float, float]] = [(0, 0)] * len(instructions)

    for i, instruction in enumerate(instructions):
        if match := re.match(RE_AT, instruction):
            g = match.groupdict()
            A[i][keys.index(g["a"])] = 1
            B[i] = (float(g["x"]), float(g["y"]))
        elif match := re.match(RE_BETWEEN, instruction):
            g = match.groupdict()
            A[i][keys.index(g["a"])] = 2
            A[i][keys.index(g["b"])] = -1
            A[i][keys.index(g["c"])] = -1
            # B[i] = (0,0)
        elif match := re.match(RE_FROM, instruction):
            g = match.groupdict()
            A[i][keys.index(g["a"])] = 1
            A[i][keys.index(g["b"])] = -1
            B[i] = (float(g["x"]), float(g["y"]))

    return A, B, keys


A, B, keys = setupMatrix(INSTRUCTIONS)


def solveMatrix(A: list[list[float]], B: list[tuple[float, float]]):
    minRow, minCol = 0, 0
    while minRow < len(A) and minCol < len(A[minRow]):
        while minCol < len(A[minRow]) and A[minRow][minCol] == 0:
            # find pivot != 0
            found = False
            for i in range(minRow, len(A)):
                if A[i][minCol] != 0:
                    # swap rows
                    A[minRow], A[i] = A[i], A[minRow]
                    B[minRow], B[i] = B[i], B[minRow]
                    found = True
                    break
            if not found:
                minCol += 1

        # divide row by itself
        pivot = A[minRow][minCol]
        A[minRow] = [col / pivot for col in A[minRow]]
        B[minRow] = (B[minRow][0] / pivot, B[minRow][1] / pivot)

        # subtract all other rows by current row times analog pivot
        for i in range(len(A)):
            if i == minRow:
                continue
            factor = A[i][minCol]
            A[i] = [A[i][j] - A[minRow][j] * factor for j in range(len(A[i]))]
            B[i] = (B[i][0] - B[minRow][0] * factor, B[i][1] - B[minRow][1] * factor)
            for j in range(len(A[i])):
                if A[i][j] == 0:
                    A[i][j] = 0.0
        # increase minRow and minCol
        minRow += 1
        minCol += 1
    return A, B


A, B = solveMatrix(A, B)
targetCol = keys.index("X")

for i in range(len(A)):
    if A[i][targetCol] != 0:
        print(A[i], B[i])
