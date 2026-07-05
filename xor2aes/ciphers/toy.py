"""The ciphers the learner builds *before* AES --- each one a wall.

Caesar (M0), the XOR stream (M1/M3), and MiniSPN (M5-M8): a 16-bit
substitution-permutation network small enough that we can enumerate its entire
input space (2^16) and compute *exact* differential probabilities. That
enumerability is the whole point --- the learner watches attacks succeed or
fail with no Monte-Carlo hand-waving.
"""

# ------------------------------------------------------------------ Caesar ---
def caesar_encrypt(text: bytes, shift: int) -> bytes:
    return bytes((b + shift) % 256 for b in text)


def caesar_decrypt(text: bytes, shift: int) -> bytes:
    return bytes((b - shift) % 256 for b in text)


# -------------------------------------------------------------- XOR stream ---
def xor_stream(data: bytes, key: bytes) -> bytes:
    """Repeating-key XOR. With len(key)==len(data) and random key, this is the
    one-time pad. Reuse the key across two messages and Eve crib-drags."""
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


# ------------------------------------------------ GF(2^4) for the toy SPN ----
GF4_MOD = 0b10011  # x^4 + x + 1, irreducible over GF(2)


def gf4_mul(a: int, b: int) -> int:
    r = 0
    for _ in range(4):
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x10:
            a ^= GF4_MOD
    return r & 0xF


# A standard 4-bit S-box (PRESENT). Max differential-table entry is 4/16 ---
# good, but not good enough to save a cipher whose *mixing* is weak.
SBOX4 = [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD,
         0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]
INV_SBOX4 = [SBOX4.index(i) for i in range(16)]


def _nibbles(state16: int) -> list[int]:
    return [(state16 >> (12 - 4 * i)) & 0xF for i in range(4)]


def _pack(ns: list[int]) -> int:
    s = 0
    for n in ns:
        s = (s << 4) | (n & 0xF)
    return s


# ---- Pluggable mixing layers (the heart of Modules 5-8). --------------------
# Each takes the 16-bit state and returns the 16-bit state. The course swaps
# them as the learner climbs, and their (avalanche, differential, branch number)
# profiles ARE the curriculum:
#
#   layer          avalanche   best differential   branch #   role
#   mix_permute      ~13%          2^-1.4             2        M8 beat 1 (weak)
#   mix_bitperm      ~49%          2^-10.5            2        M5-M7 (the trap)
#   mix_xor_neighbor  --            --                --       M8 beat 2 (no inverse)
#   mix_field        ~50%          2^-12.2            5 (MDS)  M8 beat 3 (the fix)
#
# All measured, not asserted (see tests/ and design/CRITIQUE.md).

def mix_permute(s: int) -> int:
    """Pure relocation: a cyclic shift of the four nibbles. A difference in one
    nibble simply *moves* --- it never comes to depend on other nibbles, so its
    avalanche is poor AND it dies to differential. The purest weak baseline."""
    ns = _nibbles(s)
    return _pack(ns[1:] + ns[:1])


# PRESENT-style bit permutation: bit i -> (4*i) mod 15, bit 15 -> 15.
_PLAYER = [(4 * i) % 15 for i in range(15)] + [15]


def mix_bitperm(s: int) -> int:
    """The learner's *good-looking* diffusion (Module 5): scatter the 16 bits.
    A single input-bit difference now reaches many output bits, so AVALANCHE
    looks ideal (~50%). This is the metric-betrayal cipher: superb avalanche,
    yet a permutation still only relocates differences, so a high-probability
    differential survives (~2^-10.5) and Eve breaks it anyway (Module 7)."""
    out = 0
    for i in range(16):
        if (s >> i) & 1:
            out |= 1 << _PLAYER[i]
    return out


def mix_xor_neighbor(s: int) -> int:
    """The learner's naive attempt at *combining* (Module 8, Beat 2). Each
    output nibble XORs two inputs --- diffusion that combines at last! --- but
    the matrix is singular over GF(2), so it is NOT invertible and the cipher
    becomes unusable. Tests prove the collision."""
    ns = _nibbles(s)
    return _pack([ns[0] ^ ns[1], ns[1] ^ ns[2], ns[2] ^ ns[3], ns[3] ^ ns[0]])


# An MDS matrix over GF(2^4) (branch number 5): one active input nibble forces
# all four output nibbles active --- a guarantee no permutation can give (a
# permutation's branch number is 2). Note the coefficient multiset {1,1,2,3}:
# it is exactly AES MixColumns' {2,3,1,1}. Toy and summit mix by the same
# recipe, one field apart.
MDS4 = [[1, 1, 2, 3],
        [3, 1, 1, 2],
        [2, 3, 1, 1],
        [1, 2, 3, 1]]


def mix_field(s: int) -> int:
    """Module 8's resolution: mix by multiplying in GF(2^4). Combines like the
    XOR-neighbor mixer, but every nonzero multiplier is invertible, so the
    whole layer is invertible --- diffusion you can undo. Branch number 5."""
    ns = _nibbles(s)
    return _pack([gf4_mul(MDS4[r][0], ns[0]) ^ gf4_mul(MDS4[r][1], ns[1])
                  ^ gf4_mul(MDS4[r][2], ns[2]) ^ gf4_mul(MDS4[r][3], ns[3])
                  for r in range(4)])


class MiniSPN:
    """A 16-bit substitution-permutation network with a swappable mix layer.

    rounds of:  AddKey -> SubNibbles -> Mix.  The `mix` argument is what the
    course swaps as the learner climbs: bitperm (M5-7, the trap), xor_neighbor
    (M8 wrong turn), field (M8 resolution). Small enough to enumerate all 2^16
    inputs, so every attack against it is exact."""

    def __init__(self, key: int, rounds: int = 4, mix=mix_bitperm):
        self.rounds = rounds
        self.mix = mix
        # A toy key schedule: rotate the 16-bit key each round.
        self.round_keys = [((key << (3 * r)) | (key >> (16 - 3 * r))) & 0xFFFF
                           for r in range(rounds + 1)]

    def encrypt16(self, block: int) -> int:
        s = block & 0xFFFF
        for r in range(self.rounds):
            s ^= self.round_keys[r]
            s = _pack([SBOX4[n] for n in _nibbles(s)])
            s = self.mix(s)
        s ^= self.round_keys[self.rounds]
        return s
