"""Reference solution for Module 4. CI grades it via XOR2AES_SOLUTION=1."""
from provided import KEY_SIZE, FEEDBACK_TAPS, OUTPUT_TAPS, solve_gf2
import random


def keystream(key: int, n_bits: int) -> list:
    state = key & ((1 << KEY_SIZE) - 1)
    out = []
    for _ in range(n_bits):
        out.append(_xor_taps(state, OUTPUT_TAPS))
        feedback = _xor_taps(state, FEEDBACK_TAPS)
        state = (state >> 1) | (feedback << (KEY_SIZE - 1))
    return out


def _xor_taps(state: int, taps) -> int:
    bit = 0
    for p in taps:
        bit ^= (state >> p) & 1
    return bit


def is_linear(n_bits: int = 64, trials: int = 20) -> bool:
    random.seed(1)
    for _ in range(trials):
        a = random.randrange(1 << KEY_SIZE)
        b = random.randrange(1 << KEY_SIZE)
        left = keystream(a ^ b, n_bits)
        right = [x ^ y for x, y in zip(keystream(a, n_bits), keystream(b, n_bits))]
        if left != right:
            return False
    return True


def recover_key(observed: list) -> int:
    n = len(observed)
    # Probe: column j = keystream when only key bit j is set.
    columns = [keystream(1 << j, n) for j in range(KEY_SIZE)]
    rows = []
    for i in range(n):
        r = 0
        for j in range(KEY_SIZE):
            if columns[j][i]:
                r |= (1 << j)
        rows.append(r)
    return solve_gf2(rows, observed, KEY_SIZE)
