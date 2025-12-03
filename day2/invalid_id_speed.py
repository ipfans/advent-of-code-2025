from math import ceil

def find_invalid_ids(intervals: str) -> list[int]:
    ranges = [r for r in intervals.split(",") if r]
    result: list[int] = []

    for r in ranges:
        lo, hi = map(int, r.split("-"))

        min_digits = len(str(lo))
        max_digits = len(str(hi))

        if min_digits % 2 == 1:
            min_digits += 1

        for d in range(min_digits, max_digits + 1, 2):
            L = d // 2
            base = 10 ** L
            k = base + 1  # N = p * k

            # p 必须是一个恰好 L 位的整数
            p_min_digits = 10 ** (L - 1)
            p_max_digits = 10 ** L - 1

            # 由 lo <= p*k <= hi 推出 p 的范围
            p_lo = max(p_min_digits, ceil(lo / k))
            p_hi = min(p_max_digits, hi // k)

            if p_lo > p_hi:
                continue

            for p in range(p_lo, p_hi + 1):
                n = p * base + p
                if lo <= n <= hi:
                    result.append(n)

    return sorted(result)