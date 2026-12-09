"""Lossless, resource-bounded canonical positional encodings."""
VERSION = "2.0.0"
MAX_BITS = 4096
REGISTRY = {"REP-001": {"base": 2, "lossless": True}, "REP-002": {"base": 10, "lossless": True}, "REP-003": {"base": 3, "lossless": True}}

def encode(n, base):
    if type(n) is not int or n < 1 or n.bit_length() > MAX_BITS:
        raise ValueError("positive integer within 4096 bits required")
    if type(base) is not int or not 2 <= base <= 36:
        raise ValueError("base must be an integer from 2 through 36")
    out = []
    while n:
        n, digit = divmod(n, base)
        out.append(digit)
    return tuple(reversed(out))

def decode(digits, base):
    if type(base) is not int or not 2 <= base <= 36 or not digits:
        raise ValueError("invalid base or empty digits")
    if digits[0] == 0 or any(type(d) is not int or d < 0 or d >= base for d in digits):
        raise ValueError("invalid noncanonical digits")
    n = 0
    for digit in digits:
        n = n * base + digit
        if n.bit_length() > MAX_BITS: raise ValueError("integer resource limit")
    return n
