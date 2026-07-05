"""GF(2^8) --- the finite field AES lives in.

This is the payoff of Module 8. Nothing here is magic: `gf_mul` is
grade-school multiplication done in binary, with one twist (reduce modulo an
irreducible polynomial so the answer stays a single byte). Field addition is
just XOR --- which is why the whole course could hand the learner "addition"
in Module 1 and spend eleven modules forging "multiplication" here.

Everything is pure-stdlib and byte-at-a-time so a learner can single-step it.
"""

# AES's irreducible polynomial: x^8 + x^4 + x^3 + x + 1  ==  0x11B.
# "Irreducible" is the whole game: it is what guarantees every nonzero byte
# has a multiplicative inverse, i.e. that mixing can always be undone.
AES_MODULUS = 0x11B


def xtime(a: int) -> int:
    """Multiply a byte by x (i.e. by 2), reducing mod the AES polynomial.

    This single shift-and-conditional-XOR is the atom of field multiplication.
    """
    a <<= 1
    if a & 0x100:            # overflowed 8 bits -> subtract the modulus (XOR)
        a ^= AES_MODULUS
    return a & 0xFF


def gf_mul(a: int, b: int) -> int:
    """Multiply two bytes in GF(2^8): shift-and-XOR (Russian-peasant) with
    reduction after every doubling. Addition inside the loop is XOR."""
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a       # add a into the running total (XOR = field add)
        b >>= 1
        a = xtime(a)          # a <- a * 2, staying in the field
    return result & 0xFF


def gf_pow(a: int, n: int) -> int:
    """a^n by repeated field multiplication."""
    result = 1
    for _ in range(n):
        result = gf_mul(result, a)
    return result


def gf_inverse(a: int) -> int:
    """Multiplicative inverse in GF(2^8).

    The nonzero bytes form a cyclic group of order 255, so a^255 == 1 and the
    inverse of a is a^254. (The inverse of 0 is defined as 0 by convention ---
    the one concession, and the reason AES's S-box needs its affine step.)
    """
    if a == 0:
        return 0
    return gf_pow(a, 254)


def _rotl8(x: int, n: int) -> int:
    return ((x << n) | (x >> (8 - n))) & 0xFF


def sbox_byte(b: int) -> int:
    """Generate one AES S-box entry from scratch: invert in the field, then
    apply the fixed affine map. No lookup table --- the S-box is *derived*.

    This is the Module 9 reveal in one function: SubBytes is 'take the
    multiplicative inverse' (maximally nonlinear) plus an affine scramble
    (kills the remaining algebraic structure)."""
    inv = gf_inverse(b)
    return (inv ^ _rotl8(inv, 1) ^ _rotl8(inv, 2)
            ^ _rotl8(inv, 3) ^ _rotl8(inv, 4) ^ 0x63) & 0xFF


def build_sbox() -> list[int]:
    return [sbox_byte(b) for b in range(256)]


def build_inv_sbox(sbox: list[int]) -> list[int]:
    inv = [0] * 256
    for i, s in enumerate(sbox):
        inv[s] = i
    return inv


# ---- The MixColumns layer: matrix multiply over GF(2^8). --------------------
# One column (4 bytes) times a fixed matrix. Because the matrix is MDS, a
# one-byte difference on the way in becomes an all-four-bytes difference on the
# way out --- diffusion that a mere permutation can never achieve.

def mix_column(col: list[int]) -> list[int]:
    a0, a1, a2, a3 = col
    return [
        gf_mul(a0, 2) ^ gf_mul(a1, 3) ^ a2 ^ a3,
        a0 ^ gf_mul(a1, 2) ^ gf_mul(a2, 3) ^ a3,
        a0 ^ a1 ^ gf_mul(a2, 2) ^ gf_mul(a3, 3),
        gf_mul(a0, 3) ^ a1 ^ a2 ^ gf_mul(a3, 2),
    ]


def inv_mix_column(col: list[int]) -> list[int]:
    a0, a1, a2, a3 = col
    return [
        gf_mul(a0, 14) ^ gf_mul(a1, 11) ^ gf_mul(a2, 13) ^ gf_mul(a3, 9),
        gf_mul(a0, 9) ^ gf_mul(a1, 14) ^ gf_mul(a2, 11) ^ gf_mul(a3, 13),
        gf_mul(a0, 13) ^ gf_mul(a1, 9) ^ gf_mul(a2, 14) ^ gf_mul(a3, 11),
        gf_mul(a0, 11) ^ gf_mul(a1, 13) ^ gf_mul(a2, 9) ^ gf_mul(a3, 14),
    ]
