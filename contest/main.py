def create_phone_number(lst: list) -> str:
    return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"


def duplicate_encode(text: str) -> str:
    text_lower = text.lower()
    result = []

    for char in text_lower:
        if text_lower.count(char) == 1:
            result.append("(")
        else:
            result.append(")")

    return "".join(result)


def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False

    x, y = 0, 0

    for direction in walk:
        if direction == 'n':
            y += 1
        elif direction == 's':
            y -= 1
        elif direction == 'e':
            x += 1
        elif direction == 'w':
            x -= 1

    return x == 0 and y == 0


def move_zeros(lst):
    non_zeros = []
    zeros = []
    for x in lst:
        if x != 0:
            non_zeros.append(x)
        else:
            zeros.append(x)
    return non_zeros + zeros


def find_uniq(lst: list):
    first, second = lst[0], lst[1]

    if first != second:
        third = lst[2]
        if first == third:
            return second
        else:
            return first

    for num in lst:
        if num != first:
            return num
