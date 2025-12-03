def max_jolts_result(lines: list[str]) -> int:
    def best_k_subsequence_num(line: str, k: int = 12) -> int:
        s = line.strip()
        n = len(s)
        to_pick = k
        start = 0
        result = 0

        while to_pick > 0:
            # 最远能选到的位置（保证后面还剩 to_pick-1 个位置）
            end = n - to_pick

            best_digit = -1
            best_idx = start

            # 在 [start, end] 范围内选出最大的一位
            for i in range(start, end + 1):
                d = ord(s[i]) - 48  # 比 int(s[i]) 快一点
                if d > best_digit:
                    best_digit = d
                    best_idx = i
                    if d == 9:  # 9 已经是最大，无需再找
                        break

            # 把这一位接到结果后面
            result = result * 10 + best_digit
            # 下一轮从被选中位置之后继续
            start = best_idx + 1
            to_pick -= 1

        return result

    total = 0
    for line in lines:
        if line.strip():  # 防止空行
            total += best_k_subsequence_num(line, 12)

    return total
