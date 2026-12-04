FILE_PATH = "../inputs/day04.txt"

with open(FILE_PATH, "r") as f:
    barcodes = f.read().splitlines()


def getMinInstructions(barcode: str) -> int:
    if len(barcode) == 0:
        return 0

    min_instruction = 1
    while True:
        instruction = barcode[:min_instruction]
        failed = False
        for i in range(0, len(barcode), min_instruction):
            if failed:
                break
            barcode_split = barcode[i : i + min_instruction]
            if len(barcode_split) < min_instruction:
                barcode_split += "?" * (min_instruction - len(barcode_split))
            for i in range(len(instruction)):
                if instruction[i] == "?":
                    instruction = (
                        instruction[:i] + barcode_split[i] + instruction[i + 1 :]
                    )
                elif barcode_split[i] != "?" and instruction[i] != barcode_split[i]:
                    failed = True
                    break
        if not failed:
            return min_instruction
        min_instruction += 1


print(sum([getMinInstructions(barcode) for barcode in barcodes]))

# part 2

print(getMinInstructions("".join(barcodes)))
