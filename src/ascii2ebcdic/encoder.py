from ebcdic import EBCDICCodec

codec = EBCDICCodec("cp037")

def encode_text(value: str, length: int) -> bytes:
    return codec.encode(value.ljust(length)[:length])

def encode_zoned(value: str, length: int, leading=False, trailing=False) -> bytes:
    v = value.strip()
    negative = v.startswith("-")
    v = v.lstrip("+-")
    digits = v.replace(".", "").rjust(length, "0")[-length:]
    sign = "D" if negative else "C"

    if leading:
        first = int(sign + digits[0], 16)
        return bytes([first]) + codec.encode(digits[1:])
    if trailing:
        last = int(digits[-1] + sign, 16)
        return codec.encode(digits[:-1]) + bytes([last])

    return codec.encode(digits)

def encode_comp3(value: str, length: int) -> bytes:
    v = value.strip()
    negative = v.startswith("-")
    v = v.lstrip("+-")
    digits = v.replace(".", "")
    sign = "D" if negative else "C"

    if len(digits) % 2 == 0:
        digits += sign
    else:
        digits = digits[:-1] + digits[-1] + sign

    out = bytearray()
    for i in range(0, len(digits), 2):
        out.append(int(digits[i:i+2], 16))
    return bytes(out)

def encode_comp(value: str, length: int) -> bytes:
    return int(value).to_bytes(length, "big", signed=True)
