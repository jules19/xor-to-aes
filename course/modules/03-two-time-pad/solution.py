"""Reference solution for Module 3. CI grades it via XOR2AES_SOLUTION=1."""
from provided import xor_bytes

_COMMON = b" etaoinshrd"


def combine(c1: bytes, c2: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(c1, c2))


def english_score(data: bytes) -> float:
    if not data:
        return 0.0
    good = sum((32 <= b < 127) + (bytes([b]).lower() in _COMMON) for b in data)
    return good / len(data)


def crib_drag(c1: bytes, c2: bytes, crib: bytes) -> list:
    xored = combine(c1, c2)
    results = []
    for off in range(len(xored) - len(crib) + 1):
        window = xored[off:off + len(crib)]
        revealed = bytes(w ^ c for w, c in zip(window, crib))
        results.append((english_score(revealed), off, revealed))
    results.sort(key=lambda r: r[0], reverse=True)
    return [(off, rev) for _, off, rev in results[:8]]
