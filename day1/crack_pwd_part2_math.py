def zeros_right(pos: int, d: int) -> int:
    # 右转：经过 pos+1, pos+2, ... pos+d (mod 100)
    r = (100 - pos) % 100
    k0 = 100 if r == 0 else r
    if d < k0:
        return 0
    return 1 + (d - k0) // 100


def zeros_left(pos: int, d: int) -> int:
    # 左转：经过 pos-1, pos-2, ... pos-d (mod 100)
    k0 = pos % 100
    if k0 == 0:
        k0 = 100
    if d < k0:
        return 0
    return 1 + (d - k0) // 100


def crack_pwd(instructions):
    pos = 50
    total = 0

    for instruction in instructions:
        direction = instruction[0]
        d = int(instruction[1:])

        if direction == "R":
            total += zeros_right(pos, d)
            pos = (pos + d) % 100
        else:
            total += zeros_left(pos, d)
            pos = (pos - d) % 100

    return total
