PATTERN = "roygbv"
FILE_PATH = "../inputs/day02.txt"

with open(FILE_PATH, "r") as f:
    instructions = f.read().strip()

pattern_map = {character: index for (index, character) in enumerate(PATTERN)}
distance = 0

for instruction in instructions:
    current_position = distance % len(PATTERN)
    target_position = pattern_map[instruction]

    step_distance = (
        target_position
        - current_position
        + (target_position <= current_position) * len(PATTERN)
    )
    distance += step_distance

    print(f"{PATTERN[current_position]} -> {PATTERN[target_position]}: {step_distance}")

print(distance)

# part 2
new_instructions = sorted(
    instructions,
    key=lambda position: (pattern_map[position] - 1) % len(PATTERN),
    reverse=True,
)

max_distance = 0
for instruction in new_instructions:
    current_position = max_distance % len(PATTERN)
    target_position = pattern_map[instruction]
    max_distance += (
        target_position
        - current_position
        + (target_position <= current_position) * len(PATTERN)
    )

print(max_distance)
