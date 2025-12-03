def max_jolts_result(lines: list[str]) -> int:
    result: int = 0

    for line in lines:
        max_slot: tuple[int, int, int, int, int, int, int, int, int, int,int,int] = (0,0,0,0,0,0,0,0,0,0,0,0)
        length = len(line)
        for i in range(length):
            if int(line[i]) > max_slot[0] and i < length -11:
                max_slot = (int(line[i]), 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[1] and i < length -10:
                max_slot = (max_slot[0], int(line[i]), 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[2] and i < length -9:
                max_slot = (max_slot[0], max_slot[1], int(line[i]), 0, 0, 0, 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[3]  and i < length -8:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], int(line[i]), 0, 0, 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[4] and i < length -7:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], int(line[i]), 0, 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[5] and i < length -6:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], int(line[i]), 0, 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[6] and i < length -5:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], int(line[i]), 0, 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[7] and i < length -4:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], max_slot[6], int(line[i]), 0, 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[8] and i < length -3:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], max_slot[6], max_slot[7], int(line[i]), 0, 0, 0)
                continue
            elif int(line[i]) > max_slot[9] and i < length -2:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], max_slot[6], max_slot[7], max_slot[8], int(line[i]), 0, 0)
                continue
            elif int(line[i]) > max_slot[10] and i < length -1:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], max_slot[6], max_slot[7], max_slot[8], max_slot[9], int(line[i]), 0)
                continue
            elif int(line[i]) > max_slot[11]:
                max_slot = (max_slot[0], max_slot[1], max_slot[2], max_slot[3], max_slot[4], max_slot[5], max_slot[6], max_slot[7], max_slot[8], max_slot[9], max_slot[10], int(line[i]))
                continue
        print(max_slot)
        result += max_slot[0] * 100000000000 + max_slot[1] * 10000000000 + max_slot[2] * 1000000000 + max_slot[3] * 100000000 + max_slot[4] * 10000000 + max_slot[5] * 1000000 + max_slot[6] * 100000 + max_slot[7] * 10000 + max_slot[8] * 1000 + max_slot[9] * 100 + max_slot[10] * 10 + max_slot[11]

    return result