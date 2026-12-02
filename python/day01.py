TOP_K = 3
BTM_K = 3
FILE_PATH = r"../inputs/day01.txt"

with open(FILE_PATH, "r") as f:
    numbers = [int(number) for number in f]

counter = {}

for number in numbers:
    if number not in counter:
        counter[number] = 0
    counter[number] += 1

sorted_numbers = sorted(counter.items(), key=lambda item: item[1], reverse=True)
print(sorted_numbers[:TOP_K])
product_top = 1
for number in sorted_numbers[:TOP_K]:
    product_top *= number[0]
print(product_top)

# part 2
print(sorted_numbers[-BTM_K:])
product_btm = 1
for number in sorted_numbers[-BTM_K:]:
    product_btm *= number[0]
print(product_btm)
