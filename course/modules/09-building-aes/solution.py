"""Reference solution for Module 9. Ships on purpose; the repo CI grades it via
XOR2AES_SOLUTION=1. Peeking after an honest attempt is fine; skipping the build
means you assembled AES with your eyes closed."""
from provided import gf_mul, RCON


def gf_inverse(a: int) -> int:
    if a == 0:
        return 0
    result, base, n = 1, a, 254
    while n:
        if n & 1:
            result = gf_mul(result, base)
        base = gf_mul(base, base)
        n >>= 1
    return result


def _rotl8(x, n):
    return ((x << n) | (x >> (8 - n))) & 0xFF


def sub_byte(b: int) -> int:
    inv = gf_inverse(b)
    return (inv ^ _rotl8(inv, 1) ^ _rotl8(inv, 2)
            ^ _rotl8(inv, 3) ^ _rotl8(inv, 4) ^ 0x63)


SBOX = [sub_byte(b) for b in range(256)]
INV_SBOX = [SBOX.index(i) for i in range(256)]


def sub_bytes(state, inverse=False):
    box = INV_SBOX if inverse else SBOX
    return [box[b] for b in state]


def shift_rows(state, inverse=False):
    new = state[:]
    for r in range(1, 4):
        for c in range(4):
            src = (c - r) % 4 if inverse else (c + r) % 4
            new[r + 4 * c] = state[r + 4 * src]
    return new


_FWD = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
_INV = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]


def mix_columns(state, inverse=False):
    m = _INV if inverse else _FWD
    out = state[:]
    for c in range(4):
        col = [state[r + 4 * c] for r in range(4)]
        for r in range(4):
            out[r + 4 * c] = (gf_mul(m[r][0], col[0]) ^ gf_mul(m[r][1], col[1])
                              ^ gf_mul(m[r][2], col[2]) ^ gf_mul(m[r][3], col[3]))
    return out


def add_round_key(state, round_key):
    return [s ^ k for s, k in zip(state, round_key)]


def key_expansion(key: bytes) -> list:
    words = [list(key[i:i + 4]) for i in range(0, 16, 4)]
    for i in range(4, 44):
        temp = list(words[i - 1])
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]
            temp = [SBOX[b] for b in temp]
            temp[0] ^= RCON[i // 4]
        words.append([words[i - 4][j] ^ temp[j] for j in range(4)])
    return [sum((words[4 * r + c] for c in range(4)), []) for r in range(11)]


def encrypt_block(plaintext: bytes, key: bytes) -> bytes:
    rk = key_expansion(key)
    state = list(plaintext)
    state = add_round_key(state, rk[0])
    for r in range(1, 10):
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, rk[r])
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, rk[10])
    return bytes(state)


def decrypt_block(ciphertext: bytes, key: bytes) -> bytes:
    rk = key_expansion(key)
    state = list(ciphertext)
    state = add_round_key(state, rk[10])
    for r in range(9, 0, -1):
        state = shift_rows(state, inverse=True)
        state = sub_bytes(state, inverse=True)
        state = add_round_key(state, rk[r])
        state = mix_columns(state, inverse=True)
    state = shift_rows(state, inverse=True)
    state = sub_bytes(state, inverse=True)
    state = add_round_key(state, rk[0])
    return bytes(state)
