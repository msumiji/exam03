def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if (
        not isinstance(number, str)
        or not isinstance(from_base, int)
        or not isinstance(to_base, int)
        or not (2 <= from_base <= 36)
        or not (2 <= to_base <= 36)
    ):
        return "ERROR"
    s = number.strip()
    if not s:
        return "ERROR"
    is_negative = False
    if s[0] in ("+", "-"):
        is_negative = s[0] == "-"
        s = s[1:]
        if not s:
            return "ERROR"
    s = s.upper()
    value = 0
    for ch in s:
        idx = digits.find(ch)
        if idx == -1 or idx >= from_base:
            return "ERROR"
        value = value * from_base + idx
    if value == 0:
        return "0"
    result_chars = []
    while value > 0:
        value, rem = divmod(value, to_base)
        result_chars.append(digits[rem])
    if is_negative:
        result_chars.append("-")
    return "".join(reversed(result_chars))

x = number_base_converter("1011", 2, 10)
print(x)
