def crack_pwd(instructions) -> int:
    pos = 50
    count = 0

    for instruction in instructions:
        direction = instruction[0]
        dist = int(instruction[1:])

        if direction == "R":
            pos = (pos + dist) % 100
        else:  # L
            pos = (pos - dist) % 100

        if pos == 0:
            count += 1

    return count
