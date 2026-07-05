"""Reference solution for Module 8. Peeking costs you the module's whole point:
the artifact of this course is the *experience of the wall breaking*, and that
cannot be copy-pasted. It ships anyway (pretending you can't find it online is
naive) and the repo's own CI runs the tests against it via XOR2AES_SOLUTION=1.

If you are here to check one function after an honest attempt: fine. If you are
here to skip the fight: you'll pass the tests and learn nothing.
"""
from provided import nibbles, pack, MDS4, GF4_MOD  # noqa: F401


def gf_mul(a: int, b: int, mod: int) -> int:
    width = mod.bit_length() - 1
    overflow = 1 << width
    result = 0
    for _ in range(width):
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & overflow:
            a ^= mod
    return result


def mix_xor_neighbor(state: int) -> int:
    n0, n1, n2, n3 = nibbles(state)
    return pack([n0 ^ n1, n1 ^ n2, n2 ^ n3, n3 ^ n0])


def _mix_with(matrix, state):
    ns = nibbles(state)
    return pack([gf_mul(matrix[r][0], ns[0], GF4_MOD)
                 ^ gf_mul(matrix[r][1], ns[1], GF4_MOD)
                 ^ gf_mul(matrix[r][2], ns[2], GF4_MOD)
                 ^ gf_mul(matrix[r][3], ns[3], GF4_MOD)
                 for r in range(4)])


def mix_field(state: int) -> int:
    return _mix_with(MDS4, state)


INV_MDS4 = [[0xD, 0x9, 0xE, 0xB],
            [0xB, 0xD, 0x9, 0xE],
            [0xE, 0xB, 0xD, 0x9],
            [0x9, 0xE, 0xB, 0xD]]


def inv_mix_field(state: int) -> int:
    return _mix_with(INV_MDS4, state)
