def check_number(num: str) -> bool:
    # use KMP to check if the number is valid
    length = len(num)

    for i in range(1, length // 2 + 1):
        if length % i == 0:
            candidate = num[:i]
            if candidate * (length // i) == num:
                return True
    
    return False


def invalid_id_finder(input: str) -> list[str]:
    ranges: list[str] = input.split(",")
    results: list[str]= []

    for slices in ranges:
        number_ranges: list[str, str] = slices.split("-")
        for number in range(int(number_ranges[0]), int(number_ranges[1]) + 1):
            number_str: str = str(number)
            if check_number(number_str):
                results.append(number_str)
    return results
