import re
from math import gcd
from functools import reduce

def decodeBits(bits):
    bits = bits.strip("0")
    if not bits:
        return ""

    runs = re.findall(r"1+|0+", bits)
    unit = reduce(gcd, (len(r) for r in runs))

    morse = []

    for r in runs:
        t = len(r) // unit
        if r[0] == "1":
            morse.append("-" if t >= 3 else ".")
        else:
            if t >= 7:
                morse.append("   ")
            elif t >= 3:
                morse.append(" ")

    return "".join(morse)


def decodeMorse(morseCode, table):
    morseCode = morseCode.strip()
    if not morseCode:
        return ""

    words = morseCode.split("   ")
    decoded = []

    for w in words:
        decoded.append("".join(table[ch] for ch in w.split()))

    return " ".join(decoded)