import re

FILE_PATH = "../inputs/day08.txt"

with open(FILE_PATH) as f:
    INSTRUCTIONS = f.read()

TEST_INPUT = """Seed: abcde
Password start: 60
Password length: 8"""

RE_SEED = r"Seed: (?P<seed>\w+)"
RE_START = r"Password start: (?P<pw_start>\d+)"
RE_LENGTH = r"Password length: (?P<pw_length>\d+)"


def parseInstructions(instructions: str) -> tuple[str, int, int]:
    for instruction in instructions.splitlines():
        if match := re.match(RE_SEED, instruction):
            seed = match.group("seed")
        elif match := re.match(RE_START, instruction):
            start = match.group("pw_start")
        elif match := re.match(RE_LENGTH, instruction):
            length = match.group("pw_length")

    return seed, int(start), int(length)


def getPassword(seed: str, start: int, length: int) -> str:
    startN = 0
    maxExtend = 0
    while (maxExtend * (maxExtend + 1) / 2) + len(seed) < start + length - 1:
        maxExtend += 1

        if startN * (startN + 1) / 2 < start:
            startN += 1
    startN -= 1

    # max required length to generate the password
    generatorLength = 2 * maxExtend - 1
    N = 1
    generator = seed

    while len(generator) <= generatorLength:
        generator += generator[N - 1 : N - 1 + N][::-1]
        N += 1
    generatorSlice = ""

    for i in range(startN, maxExtend + 1):
        window = generator[i - 1 : i * 2 - 1][::-1]
        generatorSlice += window

    offset = startN * (startN + 1) / 2 + len(seed)
    relativeStart = int(
        start - offset - 3
    )  # unknown why it is -3 and not -1 or -2 (as counting starts with 1)
    return generatorSlice[relativeStart : relativeStart + length]


seed, start, length = parseInstructions(INSTRUCTIONS)
print(getPassword(seed, start, length))


def bruteForce(seed, start, length):
    string = seed
    N = 1
    while len(string) < start + length:
        window = string[N - 1 : N - 1 + N][::-1]
        string += window
        N += 1

    return string[start - 1 : start + length - 1]


# print(bruteForce(seed, start, length))

# part 2
print(getPassword(seed, 100000000000000 + start, length))
