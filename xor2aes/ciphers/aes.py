"""AES-128 (FIPS-197), built entirely from the field in `field.py`.

The summit. This is deliberately the *reference* implementation the course
converges on: SubBytes/ShiftRows/MixColumns/AddRoundKey, ten rounds, the key
schedule. It is not constant-time and is not for production --- it is for
*witnessing*: it passes the published NIST vectors, and that external grader
is the course's non-negotiable proof of correctness.
"""

from .field import build_sbox, build_inv_sbox, mix_column, inv_mix_column, xtime

SBOX = build_sbox()
INV_SBOX = build_inv_sbox(SBOX)

# Round constants for the key schedule: successive powers of x in GF(2^8).
def _rcon(n: int) -> int:
    v = 1
    for _ in range(1, n):
        v = xtime(v)
    return v


def _key_expansion(key: bytes) -> list[list[int]]:
    """Expand a 16-byte key into 44 four-byte words (11 round keys)."""
    assert len(key) == 16
    words = [list(key[i:i + 4]) for i in range(0, 16, 4)]
    for i in range(4, 44):
        temp = list(words[i - 1])
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]                 # RotWord
            temp = [SBOX[b] for b in temp]             # SubWord
            temp[0] ^= _rcon(i // 4)                   # XOR round constant
        words.append([words[i - 4][j] ^ temp[j] for j in range(4)])
    return words


def _add_round_key(state: list[int], words: list[list[int]], rnd: int) -> None:
    for c in range(4):
        w = words[rnd * 4 + c]
        for r in range(4):
            state[r + 4 * c] ^= w[r]


def _sub_bytes(state, box):
    for i in range(16):
        state[i] = box[state[i]]


def _shift_rows(state, inverse=False):
    # state is column-major: index = row + 4*col
    new = state[:]
    for r in range(1, 4):
        for c in range(4):
            src = (c + r) % 4 if not inverse else (c - r) % 4
            new[r + 4 * c] = state[r + 4 * src]
    state[:] = new


def _mix_columns(state, inverse=False):
    fn = inv_mix_column if inverse else mix_column
    for c in range(4):
        col = [state[r + 4 * c] for r in range(4)]
        col = fn(col)
        for r in range(4):
            state[r + 4 * c] = col[r]


def encrypt_block(plaintext: bytes, key: bytes) -> bytes:
    assert len(plaintext) == 16
    words = _key_expansion(key)
    state = list(plaintext)
    _add_round_key(state, words, 0)
    for rnd in range(1, 10):
        _sub_bytes(state, SBOX)
        _shift_rows(state)
        _mix_columns(state)
        _add_round_key(state, words, rnd)
    _sub_bytes(state, SBOX)
    _shift_rows(state)
    _add_round_key(state, words, 10)
    return bytes(state)


def decrypt_block(ciphertext: bytes, key: bytes) -> bytes:
    assert len(ciphertext) == 16
    words = _key_expansion(key)
    state = list(ciphertext)
    _add_round_key(state, words, 10)
    for rnd in range(9, 0, -1):
        _shift_rows(state, inverse=True)
        _sub_bytes(state, INV_SBOX)
        _add_round_key(state, words, rnd)
        _mix_columns(state, inverse=True)
    _shift_rows(state, inverse=True)
    _sub_bytes(state, INV_SBOX)
    _add_round_key(state, words, 0)
    return bytes(state)


# ---- CBC mode, used only to build the Module 0 <-> Module 10 message loop. ---
def _xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def _pad(data: bytes) -> bytes:
    n = 16 - (len(data) % 16)
    return data + bytes([n]) * n


def _unpad(data: bytes) -> bytes:
    return data[:-data[-1]]


def encrypt_cbc(plaintext: bytes, key: bytes, iv: bytes) -> bytes:
    out, prev = bytearray(), iv
    for i in range(0, len(_pad(plaintext)), 16):
        block = _pad(plaintext)[i:i + 16]
        prev = encrypt_block(_xor(block, prev), key)
        out += prev
    return bytes(out)


def decrypt_cbc(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    out, prev = bytearray(), iv
    for i in range(0, len(ciphertext), 16):
        block = ciphertext[i:i + 16]
        out += _xor(decrypt_block(block, key), prev)
        prev = block
    return _unpad(bytes(out))
