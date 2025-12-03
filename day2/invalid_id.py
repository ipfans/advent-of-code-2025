def check_number(num: str) -> bool:
    prefix = num[: len(num) // 2]
    suffix = num[len(num) // 2 :]
    return prefix == suffix

def invalid_id_finder(input: str) -> list[str]:
    ranges: list[str] = input.split(",")
    results: list[str]= []

    for slices in ranges:
        number_ranges: list[str, str] = slices.split("-")
        for number in range(int(number_ranges[0]), int(number_ranges[1]) + 1):
            number_str: str = str(number)
            if len(number_str) % 2 == 1:
                continue
            if check_number(number_str):
                results.append(number_str)
    return results
