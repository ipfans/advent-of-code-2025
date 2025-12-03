def max_jolts_result(lines: list[str]) -> int:
    result: int = 0
    for line in lines:
        max_slot: tuple[int, int] = (0,0)
        length = len(line)
        for i in range(length):
            if int(line[i]) > max_slot[0] and i < length -1:
                max_slot = (int(line[i]), 0)
                continue
            elif int(line[i]) > max_slot[1]:
                max_slot = (max_slot[0], int(line[i]))
                continue
        print(max_slot)
        result += max_slot[0] * 10 + max_slot[1]
    return result
