FILE_PATH = "../inputs/day05.txt"

TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"

with open(FILE_PATH) as f:
    buttons = f.read().strip()


def btn_num(display: int, num: int):
    return display * 10 + num


def btn_mul(display: int, num: int):
    return display * num


def btn_div(display: int, num: int):
    return display // num


def btn_atob(display: int, a: int, b: int):
    return int(str(display).replace(str(a), str(b)))


def btn_bksp(display: int):
    return display // 10


def btn_oct(display: int):
    return int(oct(display)[2:])


def getButtons(inputs: str):
    buttons = []
    for input in inputs.split(" "):
        input = input[1:-1]
        if input == "bksp":
            buttons.append(btn_bksp)
        elif input == "oct":
            buttons.append(btn_oct)
        elif "->" in input:
            old, new = input.split("->")

            def closure_atob(old, new):
                return lambda display: btn_atob(display, old, new)

            buttons.append(closure_atob(old, new))
        elif input.startswith("*"):
            num = int(input[1:])

            def closure_mul(num):
                return lambda display: btn_mul(display, num)

            buttons.append(closure_mul(num))
        elif input.startswith("/"):
            num = int(input[1:])

            def closure_div(num):
                return lambda display: btn_div(display, num)

            buttons.append(closure_div(num))
        else:
            num = int(input)

            def closure_num(num):
                return lambda display: btn_num(display, num)

            buttons.append(closure_num(num))
    return buttons


def getPermutations(inputs: str, max_buttons: int = 3):
    distinct_numbers = {0}
    buttons = getButtons(inputs)

    for counter in range(len(buttons) ** max_buttons):
        display = 0
        indices = []
        current_count = counter
        while current_count != 0:
            remainder = current_count % len(buttons)
            current_count //= len(buttons)
            indices.insert(0, remainder)
        if len(indices) < max_buttons:
            indices = [0] * (max_buttons - len(indices)) + indices
        for i in indices:
            display = buttons[i](display)
        distinct_numbers.add(display)

    return distinct_numbers


dn = getPermutations(buttons)
print(dn)
print(sum(dn))

# part 2


def getDisplaysWithinLimit(inputs: str, limit: int):
    checked_numbers = set()
    unchecked_numbers = {0}
    buttons = getButtons(inputs)

    while len(unchecked_numbers):
        current_display = unchecked_numbers.pop()
        for button in buttons:
            new_display = button(current_display)
            if new_display > limit:
                continue
            if new_display not in checked_numbers:
                unchecked_numbers.add(new_display)

        checked_numbers.add(current_display)

    return checked_numbers


displays = getDisplaysWithinLimit(buttons, 9999)
print(sum(displays))
